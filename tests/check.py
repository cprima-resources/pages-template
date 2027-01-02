# /// script
# requires-python = ">=3.10"
# dependencies = ["websockets>=14,<16", "pypdf>=5,<7"]
# ///
"""Tests this styleguide together with web-assets, in a hidden browser, in every theme and three widths.

Run: uv run tests/check.py BROWSER [--assets FOLDER_OR_ADDRESS] [--address URL] [--quick] [--release] [--pictures FOLDER] [--only PAGE,PAGE]

BROWSER    a Chromium-based browser; it gets a new, empty profile and is closed at the end
--assets   the web-assets to test with: its folder "public", or an address. Without it, the published one
--address  tests a published styleguide instead of the files in public/
--quick    leaves out the walk through all pages in all themes
--release  also fails when something is marked as not set yet, or a shared link does not answer
--pictures saves pictures of the pages, wide and narrow, light and dark, and does not test
"""

import argparse
import atexit
import base64
import functools
import hashlib
import html
import http.server
import io
import json
import pathlib
import re
import shutil
import struct
import subprocess
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
import zlib

import pypdf
from websockets.sync.client import connect

from browser import browser

FOLDER = pathlib.Path(__file__).resolve().parent
PUBLISHED = "https://assets.cprima.net"
PUBLISHED_SITE = "https://cprima-resources.github.io/pages-template"
THEMES = ("solarized-light", "solarized-dark", "own")
WIDTHS = (390, 820, 1440)

options = argparse.ArgumentParser()
options.add_argument("browser")
options.add_argument("--address")
options.add_argument("--assets")
options.add_argument("--quick", action="store_true")
options.add_argument("--release", action="store_true")
options.add_argument("--pictures", type=pathlib.Path)
options.add_argument("--update", action="store_true", help="with --part look: take new reference pictures of the layouts; look at them before you keep them")
options.add_argument("--only", default="")
options.add_argument("--part", default="", help="only these checks, for example footer,edge,pages")
options = options.parse_args()


class Handler(http.server.SimpleHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map,
                      ".js": "text/javascript", ".mjs": "text/javascript", ".woff2": "font/woff2", ".css": "text/css", ".svg": "image/svg+xml", ".json": "application/json"}

    def log_message(self, *args):
        pass


class Assets(Handler):
    def end_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        super().end_headers()


class Site(Handler):
    """The styleguide, with the address of the web-assets under test, and stand-ins for a website's own files."""

    copy = said = None

    def reply(self, text, kind):
        data = text.encode()
        self.send_response(200)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        path, _, query = self.path.partition("?")
        if path in ("/assets.js", "/published/assets.js"):
            self.reply(re.sub(r'(PUBLISHED|LOCAL) = "[^"]+"', lambda m: f'{m[1]} = "{assets_address}"', loader), "text/javascript")
        elif path == "/made-of-llms.html":
            self.reply(f"""<!DOCTYPE html><html lang="en" data-layout="webpage"><head><meta charset="utf-8"><title>Test</title>
<link rel="icon" href="data:,">{self.head}
<script>themes.choose("solarized-light")</script></head><body><header data-region="header"><theme-switcher></theme-switcher></header>
<main data-region="main"><wa-button>Test</wa-button><ui-state kind="empty" heading="Test"></ui-state></main><footer data-region="footer"></footer>
<script type="module">import {{ notify }} from "ui"; await notify("Test"); window.noticed = true;</script></body></html>""", "text/html; charset=utf-8")
        elif path == "/own/kit.js":
            self.reply("", "text/javascript")
        elif path == "/own/kit-icon.js":  # a kit that has the icon of the brand; the sign is a made-up one
            self.reply(f"document.head.append(Object.assign(document.createElement('style'), {{ textContent: '.fa-{BRAND['name']} {{ --fa: \"\\\\f0eb\" }}' }}))", "text/javascript")
        elif query.startswith("sources="):
            names = {"files": 'data-ui-icons="/own/icons" data-ui-components="/own/components"',
                     "kit": 'data-ui-icons-kit="/own/kit.js" data-ui-components-kit="/own/kit.js"',
                     "icon": 'data-ui-icons-kit="/own/kit-icon.js"',
                     "missing": 'data-ui-icons="/own/none" data-ui-components="/own/none"'}[query[8:]]
            self.reply((FOLDER.parent / "public" / path[1:]).read_text("utf-8").replace("<html ", f"<html {names} ", 1), "text/html; charset=utf-8")
        else:
            super().do_GET()

    def translate_path(self, path):
        for name, folder in (("icons", "fontawesome"), ("components", "webawesome")):
            if path.startswith(f"/own/{name}/") and assets_folder:
                return str(assets_folder / folder / versions[folder] / path[len(f"/own/{name}/"):].split("?")[0])
        if path.startswith("/published/") and self.copy:
            file = self.copy / path[len("/published/"):].split("?")[0]
            return str(file if file.exists() else FOLDER.parent / "public" / file.relative_to(self.copy))
        return super().translate_path(path)


class Page:
    """One tab, controlled over the browser's own test connection."""

    def __init__(self, address):
        self.socket = connect(address, max_size=None, ping_interval=None, max_queue=None, compression=None)
        self.number = 0
        self.problems = []
        self.requests = {}
        self.answered = set()
        for part in ("Page", "Runtime", "Network", "Log"):
            self.send(f"{part}.enable")

    def send(self, method, **values):
        self.number += 1
        mine = self.number
        self.socket.send(json.dumps({"id": mine, "method": method, "params": values}))
        while True:
            message = json.loads(self.socket.recv(timeout=60))
            if message.get("id") == mine:
                if "error" in message:
                    raise RuntimeError(f"{method}: {message['error']['message']}")
                return message["result"]
            self.event(message.get("method"), message.get("params", {}))

    def event(self, name, values):
        if name == "Runtime.exceptionThrown":
            details = values["exceptionDetails"]
            self.problems.append("script error: " + details.get("exception", {}).get("description", details["text"])[:300])
        elif name == "Runtime.consoleAPICalled" and values["type"] in ("error", "assert"):
            self.problems.append("error message: " + " ".join(str(a.get("value", a.get("description"))) for a in values["args"])[:300])
        elif name == "Log.entryAdded" and values["entry"]["level"] == "error":
            self.problems.append(f"browser: {values['entry']['text']} {values['entry'].get('url', '')}"[:300])
        elif name == "Page.javascriptDialogOpening":  # the page waits for an answer, and so would this test
            self.problems.append(f"a dialog of the browser opened: {values['type']} {values['message']}"[:300])
            self.number += 1
            self.socket.send(json.dumps({"id": self.number, "method": "Page.handleJavaScriptDialog", "params": {"accept": False}}))
        elif name == "Network.requestWillBeSent":
            address = values["request"]["url"]
            self.requests[values["requestId"]] = address
            parts = urllib.parse.urlsplit(address)
            if parts.scheme in ("http", "https") and parts.netloc not in ALLOWED:
                self.problems.append(f"request to another address: {address}")
        elif name == "Network.responseReceived":
            self.answered.add(values["response"]["url"])
            if values["response"]["status"] >= 400:
                self.problems.append(f"answer {values['response']['status']}: {values['response']['url']}")
        elif name == "Network.loadingFailed" and not values.get("canceled"):
            self.problems.append(f"request failed: {self.requests.get(values['requestId'])} {values['errorText']}")

    def run(self, script):
        answer = self.send("Runtime.evaluate", expression=script, awaitPromise=True, returnByValue=True, userGesture=True)
        if "exceptionDetails" in answer:
            details = answer["exceptionDetails"]
            raise RuntimeError(details.get("exception", {}).get("description", details["text"]))
        return answer["result"].get("value")

    def until(self, script, seconds=20):
        end = time.monotonic() + seconds
        while time.monotonic() < end:
            try:
                if self.run(script):
                    return True
            except RuntimeError:
                pass  # the page is being replaced just now
            time.sleep(0.03)
        return False

    def size(self, width, height=900):
        self.send("Emulation.setDeviceMetricsOverride", width=width, height=height, deviceScaleFactor=1, mobile=False)

    def key(self, key, code):
        for kind in ("keyDown", "keyUp"):
            self.send("Input.dispatchKeyEvent", type=kind, key=key, code=key, windowsVirtualKeyCode=code)

    def enter(self):
        self.send("Input.dispatchKeyEvent", type="keyDown", key="Enter", code="Enter", windowsVirtualKeyCode=13, text="\r")
        self.send("Input.dispatchKeyEvent", type="keyUp", key="Enter", code="Enter", windowsVirtualKeyCode=13)

    def open(self, page, fresh):
        if fresh:
            self.send("Page.navigate", url="about:blank")
            self.send("Page.navigate", url=f"{ADDRESS}#/{page}")
        else:
            self.run(f"location.hash = '#/{page}'")
        if not self.until(f"document.documentElement.dataset.ready === '{page}'"):
            self.problems.append("the page was not ready within 20 seconds")
        self.run("window.settled ? settled() : 0")

    def take(self):
        found, self.problems = self.problems, []
        return found

    def picture(self, file, whole):
        if whole:
            height = self.run("document.documentElement.scrollHeight")
            width = self.run("innerWidth")
            self.size(width, max(900, height))
            time.sleep(0.4)
        data = self.send("Page.captureScreenshot", format="png")["data"]
        file.write_bytes(base64.b64decode(data))


def report(where, found):
    global failures
    for problem in dict.fromkeys(found):
        failures += 1
        print(f"  {where}: {problem}", flush=True)


def expecting(tab):
    def expect(text, script, seconds=5):
        if not tab.until(script, seconds):
            tab.problems.append(f"expected: {text}")
    return expect


def frame_checks(tab):
    """The behaviour of the frame: menu, search, addresses."""
    expect = expecting(tab)
    sidebar = "document.querySelector('[data-region=sidebar]')"
    menu = "document.querySelector('.ui-menu')"
    ready = "document.documentElement.dataset.ready"
    tab.size(390, 844)
    tab.open("button", True)
    expect("the sidebar is closed on a phone", f"getComputedStyle({sidebar}).display === 'none'")
    tab.run(f"{menu}.click()")
    expect("the menu button opens the sidebar", f"getComputedStyle({sidebar}).display === 'block' && {menu}.ariaExpanded === 'true' && main.inert")
    expect("the links of the header are in it", f"{sidebar}.querySelector('.ui-narrow a[data-words=Slides]').checkVisibility()")
    tab.key("Escape", 27)
    expect("Escape closes it, and the focus is on the button", f"getComputedStyle({sidebar}).display === 'none' && document.activeElement === {menu} && !main.inert")
    tab.run(f"{menu}.click(); {sidebar}.querySelector('a[href=\"#/card\"]').click()")
    expect("choosing an entry shows it and closes the sidebar", f"{ready} === 'card' && getComputedStyle({sidebar}).display === 'none'")
    tab.size(1440)
    tab.run(f"{sidebar}.querySelector('ui-search').focus()")
    tab.send("Input.insertText", text="slider")
    expect("the search leaves what fits", "(() => { const left = [...pages.querySelectorAll('a')].filter((e) => e.checkVisibility()); return left.length === 1 && left[0].hash === '#/slider' })()")
    expect("the search says how many it found", f"/^1 of \\d+/.test({sidebar}.querySelector('[role=status]').textContent)")
    tab.enter()
    expect("Enter opens the entry found", f"{ready} === 'slider' && {sidebar}.querySelector('ui-search').query === ''")
    expect("the focus is on the heading", "document.activeElement.localName === 'h1'")
    tab.run("history.back()")
    expect("back shows the page before", f"{ready} === 'card'")
    tab.send("Input.dispatchKeyEvent", type="keyDown", key="k", code="KeyK", windowsVirtualKeyCode=75, modifiers=2)
    tab.send("Input.dispatchKeyEvent", type="keyUp", key="k", code="KeyK", windowsVirtualKeyCode=75, modifiers=2)
    expect("Ctrl+K opens the palette", "document.querySelector('ui-palette dialog').open && document.activeElement.role === 'combobox'")
    tab.send("Input.insertText", text="solarized-orange")
    tab.key("ArrowDown", 40)
    tab.key("ArrowUp", 38)
    expect("one result is marked", "document.querySelectorAll('ui-palette [aria-selected=true]').length === 1")
    tab.enter()
    expect("Enter opens the result", f"{ready} === 'solarized-orange' && !document.querySelector('ui-palette dialog').open")
    tab.send("Page.navigate", url=f"{ADDRESS}?again#/button/sizes")
    expect("the address of a section leads to it",
           f"{ready} === 'button' && Math.abs(document.getElementById('section-sizes').getBoundingClientRect().top - 80) < 30", 15)
    expect("the outline marks the section being read", "document.querySelector('[data-region=aside] a[aria-current]')?.textContent === 'Sizes'")
    tab.run("location.hash = '#/nothing'")
    expect("an unknown address says so", "main.querySelector('h1').textContent === 'Page not found'")
    tab.run("location.hash = '#/filter-box/and-more'")
    expect("it offers names that are like it, and the address stays", "main.querySelector('.ui-near a').textContent.startsWith('Filter') && main.textContent.includes('#/filter-box') && location.hash === '#/filter-box/and-more' && document.title.startsWith('Page not found')")
    tab.run("location.hash = '#/<img src=x>'")
    expect("an address is text and no markup", "main.querySelector('h1').textContent === 'Page not found' && !main.querySelector('img')")
    tab.run("import('./site.js').then((site) => { window.movedPages = site.moved; window.pageNames = new Set(site.pages.map((page) => page.id)); })")
    expect("every old name leads to a page that exists, and is none itself", "Object.entries(window.movedPages ?? {}).length > 40 && Object.entries(movedPages).every(([old, now]) => pageNames.has(now) && !pageNames.has(old))")
    tab.run("location.hash = '#/filters'")
    expect("an old name leads to the page, under its new address", f"{ready} === 'filter-checkboxes' && location.hash === '#/filter-checkboxes'")
    tab.run("location.hash = '#/pattern-prices/three-tiers'")
    expect("an old name keeps its section", f"{ready} === 'price-tiers' && location.hash === '#/price-tiers/three-tiers'")
    tab.send("Page.navigate", url=f"{ADDRESS}?skip#/start")
    expect("the start page", f"{ready} === 'start'", 15)
    tab.key("Tab", 9)
    expect("the first stop of the Tab key is the skip link", "document.activeElement.className === 'ui-skip'")
    tab.run("document.activeElement.click()")
    expect("the skip link leads to the content", "document.activeElement === main")
    tab.run("themes.choose('own')")
    tab.send("Page.navigate", url=f"{ADDRESS}?theme#/start")
    expect("the chosen theme is kept", "document.documentElement.dataset.theme === 'own'", 15)
    tab.run("themes.choose('solarized-light')")
    report("frame", tab.take())


# What every pattern does, on its own page: page, what is expected, what is done first, what must then be true.
BEHAVIOUR = [
    ("navigation-tree", "the group around the current entry is open", "", "document.querySelector('#tree-example [aria-current]').closest('details').open"),
    ("navigation-tree", "a closed group stays closed", "", "!document.querySelector('#tree-closed details').open"),
    ("search", "a search filters its tree", "document.querySelector('[for=search-tree]').query = 'oak'", "[...document.querySelectorAll('#search-tree a')].filter((e) => e.checkVisibility()).length === 1"),
    ("search", "a search of its own reports", "document.getElementById('search-own').query = 'ch'", "document.getElementById('search-own').textContent.includes('chair')"),
    ("filter-checkboxes", "values of one group add up, groups narrow down", "document.querySelector('#filter-orders [value=Open]').click(); document.querySelector('#filter-orders [value=Late]').click(); document.querySelector('#filter-orders [value=Oak]').click()", "document.querySelectorAll('#filter-list li').length === 2"),
    ("filter-checkboxes", "clearing shows all", "document.querySelector('#filter-orders .ui-button').click()", "document.querySelectorAll('#filter-list li').length === 4 && document.querySelector('#filter-orders .ui-button').hidden"),
    ("table-of-contents", "a new section is listed", "document.getElementById('toc-add').click()", "document.querySelectorAll('#toc-grows a').length === 3"),
    ("breadcrumb-trail", "the last entry is no link", "", "document.querySelector('#crumbs-three li:last-child span').ariaCurrent === 'page' && document.querySelectorAll('#crumbs-three a').length === 2"),
    ("code-viewer", "the code is copied", "navigator.clipboard.writeText = async (text) => { window.copied = text }; document.querySelector('#code-set button').click()", "window.copied.includes('--theme-text') && document.querySelector('#code-set [role=status]').textContent === 'Copied'"),
    ("resizable-panels", "the arrow key moves the border", "window.panel = document.querySelector('.ui-demo wa-split-panel'); window.before = panel.position; panel.shadowRoot.querySelector('[part~=divider]').dispatchEvent(new KeyboardEvent('keydown', { key: 'ArrowRight', bubbles: true }))", "panel.position > before"),
    ("toolbar", "one stop for the Tab key, arrows move, disabled ones are left out", "(() => { const b = document.querySelectorAll('#toolbar-example button'); b[1].focus(); b[1].dispatchEvent(new KeyboardEvent('keydown', { key: 'ArrowRight', bubbles: true })) })()", "document.activeElement.ariaLabel === 'Print' && document.querySelectorAll('#toolbar-example [tabindex=\"0\"]').length === 1"),
    ("status-bar", "a fact is replaced", "document.getElementById('status-count').click()", "document.getElementById('status-changing').textContent === 'Counted to 1'"),
    ("console", "messages can be filtered", "(() => { const s = document.querySelector('#console-example select'); s.value = 'error'; s.dispatchEvent(new Event('change')) })()", "[...document.querySelectorAll('#console-example li')].filter((e) => e.checkVisibility()).length === 1"),
    ("console", "and emptied", "document.querySelector('#console-example button').click()", "document.querySelector('#console-example .ui-console-bar span').textContent === '0 entries'"),
    ("notifications", "a message appears", "document.querySelector('[data-kind=success]').click()", "[...document.querySelectorAll('wa-toast-item')].some((e) => e.textContent.includes('was saved'))"),
    ("loading-and-error-states", "an error is announced", "", "document.querySelector('ui-state[kind=error]').role === 'alert' && document.querySelector('ui-state[kind=loading]').ariaBusy === 'true'"),
    ("price-tiers", "monthly is shown first, with currency, period and tax", "", "document.querySelector('[data-highlight] .ui-price').textContent === '€12 per month' + 'including 19 % tax'"),
    ("price-tiers", "yearly changes price and text together, also for screen readers", "document.querySelector('.ui-period input[value=year]').click()", "document.querySelector('[data-highlight] .ui-price').textContent === '€120 per year' + 'including 19 % tax, that is €10 per month' && document.querySelector('ui-prices [role=status]').textContent === 'All prices are per year, including 19 % tax.'"),
    ("price-tiers", "the highlighted tier says so in words", "", "document.querySelector('[data-highlight] .ui-tier-mark').textContent.trim() !== ''"),
    ("feature-comparison", "every cell knows its column", "", "document.querySelector('ui-compare td:nth-child(3)').dataset.label === 'Team' && document.querySelector('ui-compare table').role === 'table'"),
    ("questions-and-answers", "a question opens", "document.querySelectorAll('.ui-questions summary')[1].click()", "document.querySelectorAll('.ui-questions details')[1].open"),
    ("hero", "one main action", "", "[...document.querySelectorAll('.ui-hero')].every((e) => e.querySelectorAll('wa-button').length === 1)"),
    ("announcement-bar", "the bar spans its place", "", "document.querySelector('.ui-announcement').getBoundingClientRect().width > 300"),
    ("call-to-action-band", "the action is in the band", "", "document.querySelector('.ui-band wa-button') !== null"),
    ("feature-grid", "the pieces stand side by side", "", "new Set([...document.querySelector('.ui-features').children].map((e) => e.getBoundingClientRect().top)).size === 1"),
    ("customer-quote", "the quote is marked as a placeholder", "", "[...document.querySelectorAll('.ui-quote')].every((e) => /placeholder/i.test(e.textContent))"),
    ("logo-row", "the logos are marked as placeholders", "", "[...document.querySelectorAll('.ui-logos li')].every((e) => /placeholder/i.test(e.textContent))"),
    ("own-files-or-kit", "the free files are in use", "", "document.getElementById('sources-now').textContent === 'components:free icons:free'"),
    ("gallery", "eight or more pictures of equal size, several in a row", "", "(() => { const all = [...document.querySelectorAll('#gallery img')].map((e) => e.getBoundingClientRect()); return all.length >= 8 && all.every((e) => Math.abs(e.width - all[0].width) < 1 && Math.abs(e.height - all[0].height) < 1) && all.filter((e) => e.top === all[0].top).length >= 3 && [...document.querySelectorAll('#gallery figcaption')].every((e) => e.checkVisibility() && e.textContent) })()"),
    ("gallery", "a picture opens large", "document.querySelector('#gallery wa-lightbox-item').click()", "[...document.querySelectorAll('#gallery')].some((e) => e.open || e.shadowRoot.querySelector('dialog')?.open || e.matches(':state(open)'))"),
    ("picture-with-marks", "the mask layer is below the drawing layer, and its hole does not touch the drawing", "", "(() => { const [mask, drawing] = document.querySelectorAll('#annotated [data-layer]'); return mask.dataset.layer === 'mask' && drawing.dataset.layer === 'drawing' && mask.querySelector('[data-kind=dim]').getAttribute('mask') && !drawing.querySelector('[mask]') && !drawing.closest('[mask]') && mask.querySelectorAll('mask rect').length === 2 })()"),
    ("picture-with-marks", "a kind can be switched off", "document.querySelector('#annotated input[value=dim]').click()", "getComputedStyle(document.querySelector('#annotated [data-kind=dim]')).display === 'none' && getComputedStyle(document.querySelector('#annotated [data-kind=rectangle]')).display !== 'none'"),
    ("start", "the lead sentence in solarized-orange is large and bold", "", "(() => { const s = getComputedStyle(document.querySelector('.ui-statement')); return parseFloat(s.fontSize) >= 18.66 && s.fontWeight >= 700 && !contrastProblems().length })()"),
    ("start", "the same colour on ordinary text is found", "document.querySelector('.ui-statement').insertAdjacentHTML('afterend', '<p id=small-orange style=\"color: var(--solarized-orange)\">Ordinary text</p>')", "contrastProblems().some((e) => e.includes('Ordinary text'))"),
    ("stacked-bars", "eight bars; the arrow keys say their values", "(() => { const all = document.querySelectorAll('#bars .ui-chart-part'); all[0].focus(); all[0].dispatchEvent(new KeyboardEvent('keydown', { key: 'ArrowRight', bubbles: true })); })()", "document.querySelectorAll('#bars .ui-chart-part').length === 8 && document.querySelector('#bars output').textContent === 'Feb: Phone 21 thousand visits, Computer 39 thousand visits; together 60 thousand visits' && document.activeElement.ariaLabel.startsWith('Feb')"),
    ("stacked-bars", "the heights agree with the numbers", "", "(() => { const box = (at, which) => document.querySelectorAll('#bars .ui-chart-part')[at].querySelector(which).getBoundingClientRect().height; return Math.abs(box(0, '.ui-fill-full') / box(7, '.ui-fill-full') - 18 / 45) < .03 && Math.abs(box(0, '.ui-fill-hatched') / box(0, '.ui-fill-full') - 41 / 18) < .05 })()"),
    ("stacked-bars", "the table holds the same numbers and the right sums", "", "(() => { const lines = [...document.querySelectorAll('#bars tbody tr')].map((e) => [...e.children].map((c) => c.textContent)); return lines.length === 8 && lines.every(([, a, b, sum]) => +a + +b === +sum) && lines[7].join() === 'Aug,45,27,72' })()"),
    ("stacked-bars", "missing is not zero", "", "(() => { const all = [...document.querySelectorAll('#bars-edge .ui-chart-part')]; return all.length === 4 && all[1].querySelector('text:last-of-type').textContent === '0' && all[2].querySelector('.ui-missing').textContent === '?' && all[2].ariaLabel.includes('Summer no value') && !all[1].querySelector('.ui-missing') })()"),
    ("stacked-bars", "wrong data gives a sentence that names the place", "", "(() => { const e = document.querySelector('#bars-wrong [role=alert]'); return e.textContent.includes('January') && e.textContent.includes('many') && !document.querySelector('#bars-wrong svg') })()"),
    ("stacked-bars", "every kind of wrong data is refused", "", "chartCases().length === 0"),
    ("scorecard", "zero is shown, and missing is called missing", "", "(() => { const all = [...document.querySelectorAll('#scores dd:not(.ui-score-note)')].map((e) => e.textContent); return all.join('|') === '249 thousand|26 s|0|no value' })()"),
    ("scorecard", "a very large number stays in its place", "", "(() => { const e = document.querySelector('#scores-edge dd'); return e.textContent === '7,500,000,000,000,000' && e.scrollWidth <= e.clientWidth + 1 })()"),
    ("ranked-table", "the largest first, equal ones share a place, the missing one is last", "", "[...document.querySelectorAll('#rank tbody tr')].map((e) => e.children[0].textContent + ' ' + e.children[1].textContent).join() === '1 Ladder,2 Drill,3 Hand saw,3 Level,5 Glue clamp,– Workbench' && document.querySelector('#rank [aria-sort]').textContent === 'Loans'"),
    ("process", "four steps, and the way back with its reason", "", "document.querySelectorAll('#process .ui-chart-part').length === 4 && document.querySelectorAll('#process .ui-way').length === 4 && document.querySelectorAll('#process .ui-chart-part')[2].ariaLabel === 'Approval: on to Published (if clear), or back to Draft (not clear: write again)'"),
    ("layers", "the thickness is the number", "", "(() => { const all = [...document.querySelectorAll('#strata .ui-chart-part')]; const high = (at) => all[at].querySelector('.ui-layer').getBBox().height; return all.length === 7 && !all[4].querySelector('.ui-layer') && Math.abs(high(1) / high(3) - 131 / 96) < .12 })()"),
    ("layers", "labels never cover each other", "", "['strata', 'strata-edge'].every((id) => { const all = [...document.querySelectorAll(`#${id} text`)].map((e) => e.getBoundingClientRect()); return all.every((e, at) => !at || e.top >= all[at - 1].bottom - 4) })"),
    ("incident-timeline", "true distances on the scale, and the time between", "", "(() => { const x = [...document.querySelectorAll('#incident .ui-event')].map((e) => +e.getAttribute('cx')); return Math.abs((x[2] - x[1]) / (x[1] - x[0]) - 24 / 3) < .01 && document.querySelectorAll('#incident .ui-events small')[1].textContent.trim() === '24 min later' })()"),
    ("incident-timeline", "close events stand above each other", "", "new Set([...document.querySelectorAll('#incident-edge .ui-event')].map((e) => e.getAttribute('cy'))).size === 3"),
    ("checklist", "ticking counts what is left", "document.querySelector('#check-do input').click()", "document.querySelector('#check-do [role=status]').textContent === '3 of 4 still to do'"),
    ("photograph", "the proportions hold", "", "(() => { const e = document.querySelector('.ui-photo > ui-art').getBoundingClientRect(); return Math.abs(e.width / e.height - 1.5) < .02 })()"),
    ("photo-essay", "three sizes, in order, each with caption and credit", "", "(() => { const all = [...document.querySelectorAll('#essay > li')]; return new Set(all.map((e) => Math.round(e.getBoundingClientRect().width))).size === 3 && all.every((e) => e.querySelector('figcaption span').textContent && e.querySelector('figcaption small').textContent) })()"),
    ("infographic", "the signs agree with the words", "", "[...document.querySelectorAll('ui-units')].every((e) => e.querySelectorAll('.ui-unit-full').length === +e.getAttribute('value') && e.querySelectorAll('path').length === +e.getAttribute('of') && e.textContent.startsWith(`${e.getAttribute('value')} of ${e.getAttribute('of')} `))"),
    ("statistical-chart", "a missing year is a gap in the line", "", "document.querySelector('#plot-line .ui-chart-place > svg .ui-line-0').getAttribute('d').split('M').length === 3 && document.querySelectorAll('#plot-line .ui-chart-part').length === 15"),
    ("statistical-chart", "the heights of the bars agree with the numbers", "", "(() => { const all = [...document.querySelectorAll('#plot-bar .ui-chart-part')].map((e) => e.querySelector('.ui-fill-full')?.getBBox().height ?? 0); return all.length === 4 && Math.abs(all[0] / all[1] - 34 / 21) < .01 && all[3] === 0 })()"),
    ("statistical-chart", "every point says its name and both values", "", "document.querySelectorAll('#plot-scatter .ui-chart-part').length === 10 && document.querySelector('#plot-scatter .ui-chart-part').ariaLabel === 'Hand saw, 0.6 kg: 2 days'"),
    ("statistical-chart", "the points stand where the numbers say", "", "(() => { const at = (e) => document.querySelectorAll('#plot-scatter .ui-chart-part .ui-catch')[e]; const x = (e) => +at(e).getAttribute('cx'), y = (e) => +at(e).getAttribute('cy'); return Math.abs((x(9) - x(0)) / (x(7) - x(0)) - (11 - .6) / (9.5 - .6)) < .01 && Math.abs((y(0) - y(7)) / (y(0) - y(8)) - 10 / 7) < .01 })()"),
    ("statistical-chart", "long names become a list, and missing is not zero", "", "document.querySelectorAll('#plot-long ol li').length === 4 && document.querySelector('#plot-long .ui-missing').textContent === '?'"),
    ("data-table", "same decimals in a column, and the right sum", "", "(() => { const line = (e) => [...e.children].map((c) => c.textContent).join('|'); return line(document.querySelector('#figures tbody tr')) === 'Ash|48|1.250|2024' && line(document.querySelector('#figures tbody tr:last-child')) === 'Pear|no value|no value|not counted' && line(document.querySelector('#figures tfoot tr')) === 'Together|1,199|23.125|' })()"),
    ("event-timeline", "five events beside each other, four below each other", "", "(() => { const tops = (id) => new Set([...document.querySelectorAll(`#${id} .ui-timeline > li`)].map((e) => Math.round(e.getBoundingClientRect().top))).size; return tops('timeline-across') === 1 && tops('timeline-down') === 4 })()"),
    ("pull-quote", "the sentence stands in the text, too", "", "(() => { const said = document.querySelector('#pulled aside').textContent.replace(/[“”.]/g, '').trim(); return [...document.querySelectorAll('#pulled > p')].some((e) => e.textContent.includes(said)) && document.querySelector('#pulled aside').ariaHidden === 'true' })()"),
    ("diagram", "six parts say what they are connected with", "", "document.querySelectorAll('#diagram .ui-chart-part').length === 6 && document.querySelectorAll('#diagram .ui-chart-part')[1].ariaLabel === 'Desk: to and from Person (asks), to Shelf (fetches), to Register (writes)'"),
    ("diagram", "a line through another part is refused", "", "document.querySelector('#diagram-wrong [role=alert]').textContent.includes('another part stands between') && !document.querySelector('#diagram-wrong svg')"),
    ("classified-group", "no entry is broken across two columns", "", "[...document.querySelectorAll('#classifieds .ui-ad')].length === 8 && [...document.querySelectorAll('#classifieds .ui-ad')].every((e) => e.getClientRects().length === 1)"),
    ("display-advertisement", "it is called an advertisement", "", "document.querySelector('#display-ad .ui-ad-mark').textContent === 'Advertisement' && document.querySelector('#display-ad .ui-ad-mark').checkVisibility()"),
    ("directory", "in the order of the alphabet", "", "(() => { const all = [...document.querySelectorAll('#directory-people dt')].map((e) => e.textContent); return all.length === 6 && all.join() === all.toSorted().join() })()"),
    ("crossword", "a clue leads to its first cell", "document.querySelector('#cross .ui-clue').click()", "document.activeElement.ariaLabel?.includes('1 across') || document.activeElement.getAttribute('aria-label').includes(' across')"),
    ("crossword", "a wrong letter is counted and marked", "(() => { const e = document.activeElement; e.value = 'Q'; e.dispatchEvent(new InputEvent('input', { bubbles: true })); document.querySelector('#cross .ui-game-controls button').click(); })()", "document.querySelector('#cross [role=status]').textContent.startsWith('1 cell is wrong') && document.querySelectorAll('#cross [aria-invalid=true]').length === 1"),
    ("crossword", "the solution is right", "document.querySelectorAll('#cross .ui-game-controls button')[1].click(); document.querySelector('#cross .ui-game-controls button').click()", "document.querySelector('#cross [role=status]').textContent === 'Solved.'"),
    ("crossword", "words that do not fit are refused", "", "document.querySelector('#cross-wrong [role=alert]').textContent.includes('needs D') && !document.querySelector('#cross-wrong input')"),
    ("crossword-solution", "the filled grid has the shape of the puzzle and its words", "(async () => { const { crossword } = await import(`${assets.at.ui}/puzzles.js`); window.cross = crossword((await (await fetch('fixtures/games/crossword.json')).json()).words); })()", "(() => { const all = [...document.querySelector('#cross-solution .ui-cells').children]; return all.length === cross.rows * cross.cols && all.every((e, at) => { const cell = cross.cells.get(`${Math.floor(at / cross.cols)},${at % cross.cols}`); return cell ? e.querySelector('b').textContent === cell.letter && (e.querySelector('small')?.textContent ?? '') === String(cell.number ?? '') : e.className === 'ui-blocked'; }) })()"),
    ("sudoku", "45 cells to fill in, one stop for the Tab key", "", "document.querySelectorAll('#sudoku-first input').length === 45 && document.querySelectorAll('#sudoku-first b').length === 36 && document.querySelectorAll('#sudoku-first input[tabindex=\"0\"]').length === 1"),
    ("sudoku", "the blocks are told apart by thicker lines", "", "(() => { const at = (e) => getComputedStyle(document.querySelectorAll('#sudoku-first .ui-cell')[e]); return at(2).borderRightWidth === '2px' && at(1).borderRightWidth === '0px' && at(18).borderBottomWidth === '2px' })()"),
    ("sudoku", "only 1 to 9 are taken", "(() => { const e = document.querySelector('#sudoku-first input'); e.value = 'x'; e.dispatchEvent(new InputEvent('input', { bubbles: true })); })()", "document.querySelector('#sudoku-first input').value === ''"),
    ("sudoku", "one with many solutions is refused", "", "document.querySelector('#sudoku-wrong [role=alert]').textContent.includes('more than one solution')"),
    ("word-search", "the first and the last letter find a word", "(async () => { const { wordSearch } = await import(`${assets.at.ui}/puzzles.js`); const { letters, words } = await (await fetch('fixtures/games/word-search.json')).json(); const place = wordSearch(letters, words).get('HAMMER'); const all = document.querySelectorAll('#letters .ui-letters button'); for (const { row, col } of [place[0], place.at(-1)]) all[row * letters[0].length + col].click(); })()", "document.querySelectorAll('#letters [data-found=\"\"]').length === 6 && document.querySelector('#letters [role=status]').textContent === 'HAMMER found. 7 to go.'"),
    ("comic-strip", "four frames with descriptions, and the words are text", "", "document.querySelectorAll('#comic svg[role=img][aria-label]').length === 4 && document.querySelectorAll('#comic .ui-says p').length === 6"),
    ("comic-strip", "every figure stands on the ground", "", "[...document.querySelectorAll('#comic .ui-body')].every((e) => { const box = e.getBBox(); return box.y > 25 && Math.abs(box.y + box.height - 96) < 1 })"),
    ("quiz", "right and wrong are said, with the reason", "(() => { const pick = (at, which) => document.querySelectorAll('#quiz-charts fieldset')[at].querySelectorAll('input')[which].click(); pick(0, 1); pick(1, 0); document.querySelector('#quiz-charts [type=submit]').click(); })()", "(() => { const all = [...document.querySelectorAll('#quiz-charts .ui-answer')].map((e) => e.textContent); return all[0].startsWith('Right. ') && all[1].startsWith('Wrong. The answer is: As missing. ') && all[2] === 'No answer yet.' && document.querySelector('#quiz-charts [role=status]').textContent === '1 of 3 points. 2 are needed.' })()"),
    ("horoscope", "twelve entries of the same kind", "", "document.querySelectorAll('#stars article').length === 12 && [...document.querySelectorAll('#stars article')].every((e) => e.querySelector('h3') && e.querySelectorAll('p').length === 2)"),
    ("from-source-to-view", "another source, the same view", "(() => { const e = document.querySelector('#sources-choice select'); e.value = 'npm'; e.dispatchEvent(new Event('change')); })()", "document.querySelector('#any-source [role=status]').textContent === '120 of 120 packages' && document.querySelector('#any-source').textContent.includes('Source: npm.') && document.querySelectorAll('#any-source .ui-packages > li').length === 20"),
    ("from-source-to-view", "broken data names its place, and is not an empty list", "", "document.querySelector('#catalog-wrong [role=alert]').textContent.includes('packages[0].releases[0].date is \"yesterday\"') && !document.querySelector('#catalog-wrong input')"),
    ("filter-expression", "kind == Library", "(() => { const e = document.querySelector('#components input'); e.value = \"kind == Library\"; e.dispatchEvent(new Event('input')); })()", "(async () => { const wanted = (await (await fetch('fixtures/data/components.json')).json()).records.filter((one) => one.kind === 'Library').map((one) => one.name).join(); return wanted.length > 0 && wanted.split(',').length < 60 && [...document.querySelectorAll('ui-filter-table tbody tr')].map((e) => e.cells[0].textContent).join() === wanted && document.querySelector('#components [role=status]').textContent === `${wanted.split(',').length} of 60 components` })()"),
    ("filter-expression", "sizeKb > 100 and name ~ config", "(() => { const e = document.querySelector('#components input'); e.value = \"sizeKb > 100 and name ~ config\"; e.dispatchEvent(new Event('input')); })()", "(async () => { const wanted = (await (await fetch('fixtures/data/components.json')).json()).records.filter((one) => one.sizeKb > 100 && one.name.includes('config')).map((one) => one.name).join(); return wanted.length > 0 && wanted.split(',').length < 60 && [...document.querySelectorAll('ui-filter-table tbody tr')].map((e) => e.cells[0].textContent).join() === wanted && document.querySelector('#components [role=status]').textContent === `${wanted.split(',').length} of 60 components` })()"),
    ("filter-expression", "not tag == deprecated", "(() => { const e = document.querySelector('#components input'); e.value = \"not tag == deprecated\"; e.dispatchEvent(new Event('input')); })()", "(async () => { const wanted = (await (await fetch('fixtures/data/components.json')).json()).records.filter((one) => !one.tag.includes('deprecated')).map((one) => one.name).join(); return wanted.length > 0 && wanted.split(',').length < 60 && [...document.querySelectorAll('ui-filter-table tbody tr')].map((e) => e.cells[0].textContent).join() === wanted && document.querySelector('#components [role=status]').textContent === `${wanted.split(',').length} of 60 components` })()"),
    ("filter-expression", "(severity == error or severity == warning) and tag == network", "(() => { const e = document.querySelector('#components input'); e.value = \"(severity == error or severity == warning) and tag == network\"; e.dispatchEvent(new Event('input')); })()", "(async () => { const wanted = (await (await fetch('fixtures/data/components.json')).json()).records.filter((one) => ['error', 'warning'].includes(one.severity) && one.tag.includes('network')).map((one) => one.name).join(); return wanted.length > 0 && wanted.split(',').length < 60 && [...document.querySelectorAll('ui-filter-table tbody tr')].map((e) => e.cells[0].textContent).join() === wanted && document.querySelector('#components [role=status]').textContent === `${wanted.split(',').length} of 60 components` })()"),
    ("filter-expression", "annotation[name == owner && value ~ finance]", "(() => { const e = document.querySelector('#components input'); e.value = \"annotation[name == owner && value ~ finance]\"; e.dispatchEvent(new Event('input')); })()", "(async () => { const wanted = (await (await fetch('fixtures/data/components.json')).json()).records.filter((one) => one.annotation.some((e) => e.name === 'owner' && e.value.includes('finance'))).map((one) => one.name).join(); return wanted.length > 0 && wanted.split(',').length < 60 && [...document.querySelectorAll('ui-filter-table tbody tr')].map((e) => e.cells[0].textContent).join() === wanted && document.querySelector('#components [role=status]').textContent === `${wanted.split(',').length} of 60 components` })()"),
    ("filter-expression", "not sizeKb", "(() => { const e = document.querySelector('#components input'); e.value = \"not sizeKb\"; e.dispatchEvent(new Event('input')); })()", "(async () => { const wanted = (await (await fetch('fixtures/data/components.json')).json()).records.filter((one) => one.sizeKb === null).map((one) => one.name).join(); return wanted.length > 0 && wanted.split(',').length < 60 && [...document.querySelectorAll('ui-filter-table tbody tr')].map((e) => e.cells[0].textContent).join() === wanted && document.querySelector('#components [role=status]').textContent === `${wanted.split(',').length} of 60 components` })()"),
    ("filter-expression", "password", "(() => { const e = document.querySelector('#components input'); e.value = \"password\"; e.dispatchEvent(new Event('input')); })()", "(async () => { const wanted = (await (await fetch('fixtures/data/components.json')).json()).records.filter((one) => JSON.stringify(one).includes('password')).map((one) => one.name).join(); return wanted.length > 0 && wanted.split(',').length < 60 && [...document.querySelectorAll('ui-filter-table tbody tr')].map((e) => e.cells[0].textContent).join() === wanted && document.querySelector('#components [role=status]').textContent === `${wanted.split(',').length} of 60 components` })()"),
    ("filter-expression", "a wrong one is explained, and the last right result stays", "(() => { const e = document.querySelector('#components input'); e.value = \"kind == Tool\"; e.dispatchEvent(new Event('input')); })(); window.before = document.querySelectorAll('ui-filter-table tbody tr').length; (() => { const e = document.querySelector('#components input'); e.value = \"colour == red\"; e.dispatchEvent(new Event('input')); })()", "window.before > 0 && window.before < 60 && document.querySelectorAll('ui-filter-table tbody tr').length === window.before && document.querySelector('#components .ui-filter-error').textContent === 'Not understood: unknown field: colour.' && document.querySelector('#components input').ariaInvalid === 'true' && document.querySelector('#components [role=status]').textContent.endsWith('still for: kind == Tool') && new URL(location.href).searchParams.get('filter') === 'colour == red'"),
    ("filter-expression", "an example can be clicked, and a field goes to the place of the cursor", "document.querySelector('#components .ui-filter-line .ui-button').click(); [...document.querySelectorAll('.ui-filter-example')][0].click(); window.pressed = document.querySelectorAll('.ui-filter-example[aria-pressed=true]').length; document.querySelector('.ui-filter-fields tbody button').click()", "window.pressed === 1 && document.querySelector('#components input').value === 'kind == Library name' && document.activeElement === document.querySelector('#components input') && document.querySelectorAll('ui-filter-table tbody tr').length < 60"),
    ("filter-expression", "markup stays text", "(() => { const e = document.querySelector('#components input'); e.value = \"name ~ \\\"<img src=x>\\\"\"; e.dispatchEvent(new Event('input')); })()", "!document.querySelector('ui-filter-box img, ui-filter-table img') && document.querySelectorAll('ui-filter-table tbody tr')[0].textContent === 'Nothing fits this filter.'"),
    ("package-catalogue", "the page opens at its beginning", "", "scrollY === 0"),
    ("dictionary", "a related term is reached even when a filter hides it", "(() => { const e = document.querySelector('#dictionary input'); e.value = 'lock'; e.dispatchEvent(new Event('input')); document.querySelector('#dictionary .ui-related button').click(); })()", "document.activeElement.dataset.term === 'range' && document.querySelectorAll('#dictionary [data-term]').length === 24"),
    ("dictionary", "nothing found has a way back", "(() => { const e = document.querySelector('#dictionary input'); e.value = 'qqq'; e.dispatchEvent(new Event('input')); })()", "document.querySelector('#dictionary .ui-nothing button').textContent === 'Show all'"),
    ("package-catalogue", "a filter reaches tags, numbers and what a package needs", "(() => { const e = document.querySelector('#catalog input'); e.value = \"tag == wood and name ~ lathe\"; e.dispatchEvent(new Event('input')); })()", "(() => { const all = [...document.querySelectorAll('#catalog .ui-packages > li')]; return all.length > 0 && all.length < 12 && all.every((e) => e.querySelector('h3').textContent.includes('lathe') && [...e.querySelectorAll('.ui-tag')].some((t) => t.textContent === 'wood')) && new URL(location.href).searchParams.get('packages') === 'tag == wood and name ~ lathe' })()"),
    ("package-catalogue", "nothing fits, and there is a way back", "(() => { const e = document.querySelector('#catalog input'); e.value = \"downloads < 0\"; e.dispatchEvent(new Event('input')); })(); window.emptyCatalog = document.querySelector('#catalog .ui-nothing button').textContent; document.querySelector('#catalog .ui-nothing button').click()", "window.emptyCatalog === 'Show all' && document.querySelector('#catalog input').value === '' && document.querySelectorAll('#catalog .ui-packages > li').length === 20"),
    ("package-catalogue", "a package opens, and what it needs leads on", "(() => { const e = document.querySelector('#catalog input'); e.value = ''; e.dispatchEvent(new Event('input')); document.querySelector('#catalog .ui-packages h3 button').click(); window.firstPackage = document.querySelector('#catalog h2').textContent; })()", "document.activeElement.localName === 'h2' && [...document.querySelectorAll('#catalog h3')].map((e) => e.textContent).join() === 'Needs,Needed by,Versions' && document.querySelector('#catalog .ui-view-bar').hidden && !document.querySelector('#catalog input').checkVisibility()"),
    ("package-catalogue", "what is not known is called so", "", "(async () => (await (await fetch('fixtures/data/packages-pypi.json')).json()).packages.some((e) => e.downloads === null))().then((some) => some && document.querySelector('#catalog-one').textContent.includes('Licence'))"),
    ("dependency-graph", "every line leads to the right, and the table has as many", "", "(() => { const g = document.getElementById('graph'); return g.querySelectorAll('.ui-chart-part').length >= 10 && !g.querySelector('.ui-way-back') && g.querySelectorAll('tbody tr').length === g.querySelectorAll('.ui-way').length && g.data.edges.length === g.querySelectorAll('.ui-way').length })()"),
    ("dependency-graph", "no box covers another one", "", "(() => { const all = [...document.querySelectorAll('#graph .ui-step')].map((e) => e.getBBox()); return all.every((a, i) => all.every((b, j) => i === j || a.x + a.width <= b.x || b.x + b.width <= a.x || a.y + a.height <= b.y || b.y + b.height <= a.y)) })()"),
    ("dependency-graph", "the line that closes the circle can be seen", "", "(() => { const e = document.querySelector('#graph-circle .ui-way-back'), b = e.getBBox(), v = e.ownerSVGElement.viewBox.baseVal; return b.height > 15 && b.y + b.height <= v.height })()"),
    ("file-changes", "the heading of a file stays inside its frame", "", "[...document.querySelectorAll('#changes .ui-changed')].every((e) => { const a = e.getBoundingClientRect(), b = e.firstElementChild.getBoundingClientRect(); return b.left >= a.left && b.right <= a.right })"),
    ("step-by-step", "the slider is wide enough to choose a step", "", "document.querySelector('#trace input[type=range]').getBoundingClientRect().width >= 160"),
    ("dependency-graph", "the circle is said in words", "", "document.querySelector('#graph-circle .ui-warning').textContent === 'This goes in a circle: Chair → Table → Room → Chair' && document.querySelectorAll('#graph-circle .ui-way-back').length === 1"),
    ("entries-of-a-tracker", "thirty of 180, and more when asked", "document.querySelector('#tracker ui-timeline .ui-button').click()", "document.querySelector('#tracker [role=status]').textContent === '180 of 180 entries' && document.querySelectorAll('#tracker .ui-timeline > li').length === 60"),
    ("entries-of-a-tracker", "the board sorts by state", "(() => { const e = [...document.querySelectorAll('#tracker select')].at(-1); e.value = 'board'; e.dispatchEvent(new Event('change')); })()", "(() => { const all = [...document.querySelectorAll('#tracker .ui-board h3')].map((e) => e.textContent); return all.length === 3 && all.map((e) => +e.match(/\\d+/)[0]).reduce((a, b) => a + b) === 180 })()"),
    ("entries-of-a-tracker", "the filter works on the board too", "document.querySelector('#tracker .ui-filter-example').click()", "(() => { const [left, all] = document.querySelector('#tracker [role=status]').textContent.match(/\\d+/g).map(Number); const heads = [...document.querySelectorAll('#tracker .ui-board h3')]; return left > 0 && left < all && heads.length === 1 && +heads[0].textContent.match(/\\d+/)[0] === left })()"),
    ("code-explorer", "a part marks its lines, and its parts are made when it opens", "(() => { const e = [...document.querySelectorAll('#explorer .ui-branches details > summary')].find((one) => one.textContent.includes('Reader')); window.partsBefore = document.querySelectorAll('#explorer .ui-branches li').length; e.click(); })()", "document.querySelectorAll('#explorer .ui-branches li').length > partsBefore && document.querySelectorAll('#explorer .ui-lines [data-chosen]').length > 5"),
    ("code-explorer", "a finding leads to its line", "document.querySelector('#explorer .ui-findings button').click()", "document.querySelectorAll('#explorer .ui-lines [data-chosen]').length === 1 && document.querySelector('#explorer .ui-lines [data-chosen]').dataset.severity !== undefined"),
    ("file-changes", "the sums agree with the lines", "", "(() => { const e = document.getElementById('changes'); const said = e.querySelector('.ui-view-state').textContent.match(/(\\d+) lines came, (\\d+) lines? went/); return e.querySelectorAll('[data-sign=plus]').length === +said[1] && e.querySelectorAll('[data-sign=minus]').length === +said[2] && e.querySelectorAll('.ui-changed').length === 6 })()"),
    ("file-changes", "line numbers go on without a gap, and side by side shows the same lines", "(() => { const e = document.querySelector('#changes select'); window.plus = document.querySelectorAll('#changes [data-sign=plus]').length; e.value = 'beside'; e.dispatchEvent(new Event('change')); })()", "document.querySelectorAll('#changes [data-sign=plus]').length === plus && [...document.querySelectorAll('#changes .ui-changed')].every((file) => [...file.querySelectorAll('tbody')].every((body) => { let last = 0; for (const row of body.rows) { const n = +(row.cells[2]?.textContent || 0); if (n) { if (n <= last) return false; last = n; } } return true; }))"),
    ("step-by-step", "the last step has sorted the list", "[...document.querySelectorAll('#trace button')].at(-1).click()", "document.querySelector('#trace tbody tr').children[1].textContent === '1 3 4 7 9' && document.querySelector('#trace [aria-current=step] code').textContent.trim() === 'return list' && [...document.querySelectorAll('#trace button')].at(-1).disabled"),
    ("assessment", "several answers, points, and nothing judged that cannot be", "(() => { const at = (q) => document.querySelectorAll('#assessment fieldset')[q].querySelectorAll('input, textarea'); at(0)[2].click(); at(1)[1].click(); at(2)[0].click(); at(2)[1].click(); at(3)[0].click(); at(4)[0].value = 'Stock'; document.querySelector('#assessment [type=submit]').click(); })()", "document.querySelector('#assessment [role=status]').textContent === '4 of 6 points; 2 points more only you can give. 6 are needed.' && [...document.querySelectorAll('#assessment .ui-answer')].map((e) => e.dataset.result).join() === 'right,right,right,wrong,open'"),
    ("footer", "default, change and result stand beside each other", "", "(() => { const at = (id) => document.getElementById(id); return at('footer-default').code.includes('\"information\"') && at('footer-change').code.includes('\"visibility\": \"public\"') && at('footer-result').textContent.includes('Source repository') && new Set([...document.querySelectorAll('.ui-footer-files > section')].map((e) => Math.round(e.getBoundingClientRect().top))).size === 1 })()"),
    ("footer", "inherit, replace, remove, add and order do what they say", "", "(() => { const all = [...document.querySelectorAll('.ui-demo > site-footer')].map((e) => [...e.querySelectorAll('h3')].map((h) => h.textContent).join()); const at = (n) => document.querySelectorAll('.ui-demo > site-footer')[n]; return all[0] === 'Project,Resources,Information' && at(1).querySelector('li a[href=\"https://example.org/contact\"]') !== null && at(1).textContent.includes('Themes and icons') && all[2] === 'Resources,Information' && at(2).querySelectorAll('[data-group=resources] li').length === 2 && all[3] === 'Workshop,Information,Project,Resources' && at(3).querySelector('[data-group=resources] a').textContent === 'Design tokens' && !at(4).textContent.includes('Contact') && [0, 1, 2, 3, 4].every((n) => !at(n).problems.length) })()"),
    ("all-visualizations", "four groups, and every entry leads to a page", "", "import('./site.js').then((site) => { const all = new Set(site.pages.map((e) => e.id)); const links = [...main.querySelectorAll('table a')]; const files = new Set(site.commands.map((e) => e.href)); return main.querySelectorAll('table').length === 4 && links.length >= 42 && links.every((e) => all.has(e.hash.slice(2)) || files.has(e.href)); })"),
    ("generated-picture", "eight kinds, all different, all drawn", "", "(() => { const all = [...document.querySelectorAll('#art-kinds ui-art svg')].map((e) => e.innerHTML); return all.length === 8 && new Set(all).size === 8 && all.every((e) => e.length > 2000 && !e.includes('NaN')) })()"),
    ("generated-picture", "the same word gives the same picture, another word another", "(async () => { const { drawArt } = await import('ui'); window.artSame = drawArt('flow', 'a') === drawArt('flow', 'a') && drawArt('flow', 'a') !== drawArt('flow', 'b'); })()", "window.artSame === true"),
    ("width-switcher", "the way back to standard", "widths.choose('wide'); document.getElementById('width-reset').click()", "widths.choice === 'standard'"),
    ("domains", "every dot has its words", "", "[...document.querySelectorAll('.ui-domain')].every((e) => e.textContent.trim() && getComputedStyle(e, '::before').backgroundColor !== 'rgba(0, 0, 0, 0)')"),
    ("picture-metadata", "a good picture matches, its text is shown", "", "document.getElementById('artifact-good').dataset.state === 'match' && document.getElementById('artifact-good').textContent.includes('Example form')"),
    ("picture-metadata", "an unknown version is refused", "", "document.querySelector('ui-artifact[src]').dataset.state === 'version'"),
    ("brand-guide", "the brand guide is shown, with its tables", "", "document.querySelectorAll('#brand-text table').length >= 2 && main.textContent.includes('4.608')"),
    ("solarized-orange", "the page calculates the same as tokens.json", "", "fetch('tokens.json').then((a) => a.json()).then(({ 'solarized-orange': it }) => it.contrast.every((row, at) => { const cells = document.getElementById('orange-rows').rows[at].cells; return cells[2].textContent === row.ratio.toFixed(3) && cells[3].textContent === row.allowed_for }))"),
]


def behaviour_checks(tab):
    expect = expecting(tab)
    tab.size(1440)
    shown = None
    for page, text, before, then in BEHAVIOUR:
        if page != shown:
            tab.open(page, True)
            shown = page
            if not tab.until("![...main.querySelectorAll('[src]:is(ui-quiz, ui-timeline, ui-dictionary, ui-catalog, ui-graph, ui-tracker, ui-code-explorer, ui-comparison, ui-trace, ui-filter-box)')].some((e) => !e.childElementCount || e.ariaBusy === 'true')"):
                tab.problems.append("its data was not drawn within 20 seconds")
        if before:
            try:
                tab.run(before)
            except RuntimeError as error:
                tab.problems.append(f"{text}: {error}")
        expect(text, then)
        report(page, tab.take())
    print(len(BEHAVIOUR), "behaviours of the patterns", flush=True)


def visit(tab, path):
    # Leaving a page that still loads breaks off its requests, and it says so; that is no fault of the next page.
    before, tab.problems = tab.problems, []
    tab.send("Page.navigate", url="about:blank")
    time.sleep(.05)
    tab.run("1")
    tab.problems = before + [one for one in tab.problems if "Failed to fetch" not in one]
    tab.send("Page.navigate", url=ADDRESS + path)
    if not tab.until("document.readyState === 'complete' && document.documentElement.dataset.uiSources && !document.querySelector(':not(:defined)')"):
        tab.problems.append("the page was not ready within 20 seconds: " + tab.run("JSON.stringify([location.href, document.readyState, document.documentElement.dataset.uiSources ?? 'no sources', [...new Set([...document.querySelectorAll(':not(:defined)')].map((e) => e.localName))].slice(0, 5), performance.getEntriesByType('resource').filter((e) => !e.responseEnd || e.responseStatus >= 400 || !e.responseStatus).map((e) => e.name).slice(0, 5)])"))
    tab.run("settled()")


def explorer_checks(tab):
    expect = expecting(tab)
    ready = "document.documentElement.dataset.ready"
    cards = "document.querySelectorAll('.ui-records article').length"
    tab.size(1440)
    visit(tab, "patterns/explorer.html")
    expect("all records are listed", f"{ready} === 'all' && {cards} === 20")
    tab.run("document.querySelector('ui-search').query = 'phone'")
    expect("the search narrows them down", f"{cards} > 0 && {cards} < 5 && document.querySelector('ui-status').textContent.startsWith(String({cards}) + ' of 20')")
    tab.run("document.querySelector('ui-search').query = 'nothing like this'")
    expect("nothing fits", "document.querySelector('main ui-state[kind=empty]') !== null")
    tab.run("document.querySelector('main ui-state button').click()")
    expect("show all again", f"{cards} === 20")
    tab.run("document.querySelector('ui-filters [value=must]').click()")
    expect("a filter narrows them down", f"{cards} === 12")
    tab.run("location.hash = '#/in/colour'")
    expect("a category keeps the filter", f"{ready} === 'in/colour' && {cards} === 3 && document.querySelector('ui-tree [aria-current]').hash === '#/in/colour'")
    tab.run("document.querySelector('.ui-records a').click()")
    expect("a record opens, with its properties", f"{ready}.startsWith('record/COL') && document.querySelector('[data-region=aside] dl').textContent.includes('must')")
    expect("the breadcrumbs lead back", "document.querySelectorAll('ui-breadcrumbs a').length === 2")
    tab.run("document.querySelector('[data-ui-next]').click()")
    expect("the next record", f"{ready} === 'record/COL-01' || {ready} === 'record/COL-02' || {ready} === 'record/COL-03'")
    expect("the console says what happened", "document.querySelectorAll('ui-console li').length > 5")
    tab.run("location.hash = '#/record/none'")
    expect("an unknown record says so", "main.querySelector('h1').textContent === 'Not found'")
    report("explorer", tab.take())


def workbench_checks(tab):
    expect = expecting(tab)
    ready = "document.documentElement.dataset.ready === 'shown'"
    log = "document.querySelector('ui-console ol').textContent"
    write = "(() => {{ const f = document.querySelector('[data-ui={}]'); f.value = {}; f.dispatchEvent(new Event('input')) }})()"
    tab.size(1440)
    visit(tab, "patterns/workbench.html")
    expect("the example is shown", ready, 15)
    expect("the frame is closed off", "document.querySelector('iframe').getAttribute('sandbox') === 'allow-scripts' && document.querySelector('iframe').contentDocument === null")
    found = tab.take()
    tab.run(write.format("html", json.dumps("<p onclick='x()'>Hi</p><img src='https://example.com/a.png'><script>parent.document.title = 'broken'</script>")))
    time.sleep(1)
    expect("what was written is shown", ready, 15)
    expect("foreign addresses and scripts are refused and reported", f"{log}.includes('img-src') && {log}.includes('script-src')")
    expect("the page around it is untouched", "document.title.startsWith('Workbench')")
    asked = [address for address in tab.requests.values() if "example.com" in address]
    tab.take()  # the browser notes the refusals as errors; they are the purpose here
    if asked and any(address in tab.answered for address in asked):
        found.append("the workbench loaded from a foreign address")
    tab.run("document.querySelector('[data-ui-reset]').click()")
    expect("start again", f"document.querySelector('[data-ui=html]').value.includes('wa-card') && {ready}", 15)
    tab.run("(() => { const choice = [...document.querySelectorAll('select')].find((e) => [...e.options].some((o) => o.text === 'With mistakes')); choice.selectedIndex = [...choice.options].findIndex((o) => o.text === 'With mistakes'); choice.dispatchEvent(new Event('change', { bubbles: true })); })()")
    expect("the example with mistakes: each one is named with its line", "(() => { const all = [...document.querySelectorAll('[data-ui=problems] li')].map((e) => e.textContent); return all.length >= 4 && all.every((e) => /\\d/.test(e)); })()", 15)
    expect("the status bar counts the same", "document.querySelector('ui-status').textContent.includes(document.querySelectorAll('[data-ui=problems] li').length + ' problems')")
    tab.take()  # the picture that is missing in the example is refused, and the browser says so
    report("workbench", found + tab.take())


def tool_checks(tab):
    """What the layouts for tools do: choosing, finding, going back, and what happens with an address that leads nowhere."""
    expect = expecting(tab)
    ready = "document.documentElement.dataset.ready"
    head = "document.querySelector('main h1').textContent"

    def page(path):
        tab.size(1440)
        visit(tab, f"patterns/{path}")

    def go(address, state=None):
        tab.run(f"location.hash = {json.dumps(address)}")
        if not tab.until(f"{ready} === {json.dumps(state or address.removeprefix('#/'))}", 10):
            tab.problems.append(f"{address} was not shown; the page says {tab.run(ready)}")

    # ---- api-reference
    page("api-reference.html")
    expect("api: some hundred entries in the tree, and only the top is open", "document.querySelectorAll('#entries a').length > 300 && [...document.querySelectorAll('#entries a')].filter((e) => e.checkVisibility()).length < 15")
    tab.run("(() => { const e = document.querySelector('ui-search input'); e.value = 'BoardsReader'; e.dispatchEvent(new Event('input', { bubbles: true })); })()")
    expect("api: the search finds an entry deep inside", "[...document.querySelectorAll('#entries a')].filter((e) => e.checkVisibility()).some((e) => e.textContent.includes('BoardsReader'))")
    tab.run("(() => { const e = document.querySelector('ui-search input'); e.value = ''; e.dispatchEvent(new Event('input', { bubbles: true })); })()")
    deep = tab.run("(async () => { const all = (await (await fetch('../fixtures/data/symbols.json')).json()).symbols, by = new Map(all.map((e) => [e.id, e])); const level = (e) => e.parent ? 1 + level(by.get(e.parent)) : 1; const one = all.filter((e) => e.parameters?.length).sort((a, b) => level(b) - level(a))[0]; return [one.id, one.name, level(one), one.parameters.length] })()")
    go(f"#/{deep[0]}")
    expect("api: an entry with its way, its parameters, its outline and its title", f"{head}.startsWith({json.dumps(deep[1])}) && document.querySelectorAll('ui-breadcrumbs a').length >= {deep[2] - 1} && document.querySelectorAll('#part-parameters tbody tr').length === {deep[3]} && document.querySelectorAll('ui-toc a').length > 0 && document.title.startsWith({json.dumps(deep[1])}) && document.querySelector('#entries [aria-current]').checkVisibility()", 5)
    expect("api: the keyboard is at the new heading", "document.activeElement.localName === 'h1'")
    tab.run("history.back()")
    expect("api: back", f"{ready} === 'overview'", 5)
    tab.run("location.hash = '#/no.such.entry'")
    expect("api: an unknown entry says so", f"{head} === 'Not found'", 5)
    report("api-reference", tab.take())

    # ---- package-registry
    page("package-registry.html")
    shape = "[...document.querySelectorAll('main *')].map((e) => e.localName).filter((e) => ['ui-catalog', 'ui-filter-box', 'h1', 'h3'].includes(e)).slice(0, 8).join()"
    seen = []
    for which, name in enumerate(("NuGet", "npm", "PyPI")):
        tab.run(f"(() => {{ const e = document.querySelector('ui-toolbar select'); e.value = '{which}'; e.dispatchEvent(new Event('change')); }})()")
        expect(f"registry {name}: the data changes", f"{ready} === 'registry {which}' && document.querySelector('ui-breadcrumbs').textContent.includes('{name}') && document.querySelectorAll('.ui-packages h3').length > 5", 10)
        seen.append(tab.run(shape))
    expect("registry: the layout does not change with the source", "true" if len(set(seen)) == 1 else "false")
    tab.run("document.querySelector('[data-region=aside] button').click()")
    expect("registry: a tag in the margin filters", "document.querySelector('ui-filter-box').value.startsWith('tag == ') && !document.querySelector('ui-filter-box').error && /^\\d+ of \\d+/.test(document.querySelector('main [role=status]').textContent)")
    name = tab.run("document.querySelector('.ui-packages h3 button').textContent")
    tab.run("document.querySelector('.ui-packages h3 button').click()")
    expect("registry: a package opens, with an address and facts of its own", f"document.title.startsWith({json.dumps(name)}) && location.hash.startsWith('#/2/') && document.querySelector('[data-region=aside] h2').textContent === 'This package'", 5)
    tab.run("history.back()")
    expect("registry: back to the list", "document.querySelector('[data-region=aside] h2').textContent === 'This registry' && document.querySelectorAll('.ui-packages h3').length > 0", 5)
    tab.run("location.hash = '#/0/no-such-package'")
    expect("registry: an unknown package says so, and the list stays", "document.querySelector('main [role=alert]')?.textContent.includes('no-such-package') && document.querySelectorAll('.ui-packages h3').length > 5", 5)
    report("package-registry", tab.take())

    # ---- repository
    page("repository.html")
    tab.run("(() => { const e = document.querySelector('ui-search input'); e.value = 'test_rules'; e.dispatchEvent(new Event('input', { bubbles: true })); })()")
    expect("repository: the search finds files", "(() => { const all = [...document.querySelectorAll('#files a')].filter((e) => e.checkVisibility()); return all.length > 1 && all.every((e) => decodeURIComponent(e.hash).includes('test_rules')) })()")
    tab.run("[...document.querySelectorAll('#files a')].find((e) => e.checkVisibility()).click()")
    expect("repository: a file with its text", f"{ready}.startsWith('files/') && document.querySelector('ui-code-explorer .ui-code-parts')?.innerText.includes('lines') && !document.querySelector('ui-code-explorer select').checkVisibility() && document.querySelector('#files [aria-current]').checkVisibility()", 5)
    for address, what in (("#/changes", "document.querySelectorAll('ui-comparison .ui-changed').length === 6"), ("#/history", "document.querySelectorAll('ui-commits .ui-commits-row').length === 40"), ("#/entries", "document.querySelectorAll('ui-tracker').length === 1 && document.querySelector('ui-tracker').textContent.length > 500")):
        go(address)
        expect(f"repository: {address}", f"{what} && document.querySelector('[data-region=toolbar] [aria-current]').hash === '{address}' && document.activeElement.localName === 'h1'")
        for width in (390, 820):
            tab.size(width)
            tab.problems += [f"{address}: {one}" for one in tab.run("widthProblems()")]
        tab.size(1440)
        tab.problems += [f"{address}: {one}" for one in tab.run("contrastProblems()")]
    go("#/files/docs/manual/en/first-steps/pictures/wide/high-resolution/the-first-time-somebody-opens-the-program-and-sees-an-empty-list.png")
    expect("repository: a picture has no text, and the page says so", "document.querySelector('.ui-nothing').textContent.includes('no text')")
    go("#/files/no/such/file")
    expect("repository: an unknown file says so", f"{head} === 'Not found'")
    report("repository", tab.take())

    # ---- learning
    page("learning.html")
    tab.run("localStorage.removeItem('course-data')")
    page("learning.html")
    tab.run("document.querySelector('main a.ui-button').click()")
    expect("learning: the first lesson", f"{ready} === 'what-a-contract-is' && document.querySelectorAll('ui-breadcrumbs li').length >= 4", 5)
    tab.run("[...document.querySelectorAll('main button.ui-button')].find((e) => e.textContent === 'Mark as done').click()")
    expect("learning: done is counted, and stands in the tree as a word", "document.querySelector('progress').value === 1 && document.querySelector('#lessons [aria-current]').textContent.includes('(done)') && document.activeElement !== undefined")
    page("learning.html")
    expect("learning: and is still known after a reload", "document.querySelector('progress').value === 1 && document.querySelector('main a.ui-button').textContent.startsWith('Go on with')")
    asked = tab.run("(async () => { const walk = (all) => all.flatMap((u) => [...(u.lessons ?? []), ...walk(u.units ?? [])]); return walk((await (await fetch('../fixtures/data/lessons.json')).json()).units).find((e) => e.questions?.[0].kind === 'choice').id })()")
    go(f"#/{asked}")
    tab.run("document.querySelector('ui-quiz input[type=radio]').click()")
    tab.run("[...document.querySelectorAll('ui-quiz button')].find((e) => e.checkVisibility())?.click()")
    expect("learning: a question gives an answer at once", "/right|wrong|correct|not yet/i.test(document.querySelector('ui-quiz').textContent)", 3)
    go("#/no-such-lesson", "overview")
    expect("learning: an unknown lesson says so", f"{head} === 'Not found'")
    tab.run("localStorage.removeItem('course-data')")
    report("learning", tab.take())

    # ---- data that does not keep its contract stops in front of the page, with words
    for path, file in (("api-reference.html", "symbols"), ("package-registry.html", "packages-nuget"), ("repository.html", "files"), ("learning.html", "lessons")):
        wrong = tab.send("Page.addScriptToEvaluateOnNewDocument", source=f"{{ const real = fetch; window.fetch = (what, ...rest) => String(what).includes('{file}.json') ? Promise.resolve(new Response('{{\"contract\": \"nothing/1\"}}')) : real(what, ...rest); }}")["identifier"]
        tab.send("Page.navigate", url="about:blank")
        tab.send("Page.navigate", url=f"{ADDRESS}patterns/{path}")
        expect(f"{path}: wrong data is refused in words", "document.querySelector('main [role=alert]')?.textContent.length > 20", 15)
        tab.send("Page.removeScriptToEvaluateOnNewDocument", identifier=wrong)
    report("wrong data", tab.take())


def layout_checks(tab):
    """Every layout that is called ready has a page that keeps to it; no page uses an unknown name."""
    listed = json.load(urllib.request.urlopen(f"{assets_address}/ui/{versions['ui']}/layouts.json"))["layouts"]
    for layout in listed:
        path = f"patterns/{layout['id']}.html"
        there = answer(ADDRESS + path) == 200
        if there != (layout["status"] == "implemented"):
            report("layouts", [f"{layout['id']} is {layout['status']}, but its page is {'there' if there else 'missing'}"])
        if not there or layout["kind"] == "panel":  # panel_checks looks at these
            continue
        for theme in THEMES:
            tab.size(WIDTHS[-1])
            visit(tab, path)
            tab.run(f"themes.choose('{theme}')")
            tab.run("settled()")
            tab.until("!document.querySelector('main ui-state[kind=loading]')")
            found = tab.run("layoutProblems()")
            if tab.run("document.documentElement.dataset.layout") != layout["id"]:
                found.append("it names another layout")
            for width in WIDTHS:
                tab.size(width)
                found += tab.run("widthProblems()")
            report(f"{path}, {theme}", found + tab.take())
    used = {name for file in (FOLDER.parent / "public").rglob("*.html") for name in re.findall(r'data-layout="([\w-]+)"', file.read_text("utf-8"))}
    report("layouts", [f"{name} is used, but not in layouts.json" for name in used - {layout["id"] for layout in listed}])
    print(len([layout for layout in listed if layout["status"] == "implemented"]), "layouts", flush=True)


INVENTED = r"cream|creme|crème|beige|ivory|sand|slate|pale (?:grey|gray|blue|yellow)|navy|teal|ochre|amber|pumpkin|off-?white|(?:dark|light|our|own)[- ](?:blue|green|red|yellow|orange|brown)"
SOLARIZED = {"base03": "#002b36", "base02": "#073642", "base01": "#586e75", "base00": "#657b83", "base0": "#839496", "base1": "#93a1a1",
             "base2": "#eee8d5", "base3": "#fdf6e3", "yellow": "#b58900", "orange": "#cb4b16", "red": "#dc322f", "magenta": "#d33682",
             "violet": "#6c71c4", "blue": "#268bd2", "cyan": "#2aa198", "green": "#859900"}


def colour_name_checks(folders):
    """A Solarized colour has its Solarized name and value everywhere, and nobody invents a name for a colour."""
    found, count = [], 0
    for folder in folders:
        for file in folder.rglob("*"):
            if file.suffix not in (".html", ".js", ".ts", ".css", ".md", ".json", ".txt", ".py", ".mjs") or set(file.parts) & {
                    "node_modules", ".git", "webawesome", "fontawesome", "reveal", "fonts", "theme"} or file.name in ("check.py", "package-lock.json"):
                continue
            count += 1
            text = file.read_text("utf-8")
            words = re.findall(rf"(?<![\w-])(?:{INVENTED})(?![\w-])", text, re.I)
            if file.suffix in (".md", ".txt"):  # in ordinary text no Solarized colour goes by half its name
                prose = re.sub(r"```.*?```|`[^`]*`|\(http[^)]*\)|https?://\S+", "", text, flags=re.S)
                words += re.findall(r"(?<![\w-])(?:orange|yellow|magenta|violet|cyan|blue|red|green|base0?[0-3])(?![\w-])", prose)
            found += [f"{file.relative_to(folder.parent)}: the colour name {word!r}" for word in sorted(set(words))]
            for name, value in re.findall(r"solarized-(base0?[0-3]|yellow|orange|red|magenta|violet|blue|cyan|green)\b[\"`: |(]{1,6}(#[0-9a-f]{6})", text):
                if SOLARIZED[name] != value:
                    found.append(f"{file.relative_to(folder.parent)}: solarized-{name} is not {value}")
    report("colour names", found)
    print(count, "files read for colour names", flush=True)


def header_checks(tab):
    """Every page except slides and minimal pages has the same header: the same things, in the same place."""
    expect = expecting(tab)
    files = sorted(file for file in (FOLDER.parent / "public").rglob("*.html")
                   if re.match(r"<!DOCTYPE html>\s*<html[^>]* data-layout=", file.read_text("utf-8")))
    look = """(() => {
      const box = (e) => { const r = e.getBoundingClientRect(); return [r.left, r.top, r.width, r.height].map(Math.round).join(' '); };
      const parts = [...document.querySelectorAll('site-header > .ui-stage, site-header .ui-brand, site-header li a, site-header .ui-actions > *')];
      return parts.map((e) => [e.localName, e.matches('select, width-switcher, theme-switcher') ? '' : e.textContent.trim(), e.href ?? '', box(e)].join(' | ')
        + ' | ' + getComputedStyle(e).fontFamily.slice(0, 20));
    })()"""
    for width in (1440, 820, 390):
        tab.size(width)
        firsts = {}
        for file in files:
            path, text = file.relative_to(FOLDER.parent / "public").as_posix(), file.read_text("utf-8")
            if re.search(r'data-layout="(presentation|minimal|studio-panel|editor-panel|editor-report|sidebar-tree|sidebar-list|panel-table)"', text):
                continue
            visit(tab, path)
            tab.run("scrollTo(0, 0)")
            # On a small window only the words are compared: pages with a sidebar have a menu button before the name.
            seen = tab.run(look)
            if width < 900:
                seen = [" | ".join(part for at, part in enumerate(line.split(" | ")) if at != 3) for line in seen]
            expect(f"{path} at {width}: one band, name, four links, search, width, theme", "document.querySelectorAll('site-header > .ui-stage').length === 1 && document.querySelectorAll('header[data-region=header]').length === 1 && document.querySelector('.ui-actions [data-ui-palette]') && document.querySelector('.ui-actions width-switcher select') && document.querySelector('.ui-actions theme-switcher select')")
            page_like = re.search(r'data-layout="(webpage|landing-[a-z]+|pricing|newspaper|package-registry)"', text) is not None
            first = firsts.setdefault(page_like, (path, seen))
            if len(seen) != len(first[1]):
                tab.problems.append(f"{path} at {width}: {len(seen)} parts in the header, {len(first[1])} on {first[0]}")
            else:
                for mine, other in zip(seen, first[1]):
                    if not alike(mine, other):
                        tab.problems.append(f"{path} at {width}: header differs from {first[0]}: {mine} / {other}")
    tab.size(1440)
    visit(tab, "patterns/webpage.html")
    expect("the search of every page knows all pages", "document.querySelector('ui-palette')?.site.length > 100", 10)
    tab.run("document.querySelector('.ui-actions [data-ui-palette]').click()")
    expect("the search opens", "document.querySelector('ui-palette dialog').open")
    visit(tab, "patterns/workbench.html")
    expect("the playground says that the width has no effect", "document.querySelector('width-switcher select').selectedOptions[0].text === 'Always full' && document.querySelector('width-switcher select').title")
    visit(tab, "patterns/explorer.html")
    for name, most in (("narrow", 672), ("standard", 1120)):
        tab.run(f"widths.choose('{name}')")
        expect(f"the width {name} holds for the main part of the explorer", f"[...document.querySelectorAll('[data-region=main] > *')].every((e) => e.getBoundingClientRect().width <= {most})")
    tab.run("widths.reset()")
    visit(tab, "screenshots.html")
    expect("the current page is marked", "[...document.querySelectorAll('site-header li a[aria-current]')].map((e) => e.textContent).join() === 'Screenshots'")
    report("header", tab.take())
    print(len(files), "pages with a layout, one header", flush=True)


FOOTER_LOOK = """(() => {
  scrollTo(0, document.documentElement.scrollHeight);
  const found = [], all = document.querySelectorAll('body > footer[data-region=footer]');
  if (all.length !== 1) return [all.length + ' footers'];
  const foot = all[0], box = foot.getBoundingClientRect(), wide = document.documentElement.clientWidth;
  if (Math.abs(box.left) > 1 || Math.abs(box.width - wide) > 1) found.push('not as wide as the window: ' + Math.round(box.left) + ' + ' + Math.round(box.width) + ' of ' + wide);
  if (Math.abs(box.bottom - innerHeight) > 1) found.push('does not end at the lower edge: ' + Math.round(box.bottom) + ' of ' + innerHeight);
  for (const part of foot.querySelectorAll('h2, p, a, [data-not-set]')) {
    const r = part.getClientRects()[0];
    if (!r || r.width < 2) { if (!part.matches('[data-variant=minimal] h2')) found.push('not visible: ' + part.textContent); continue; }
    const x = r.left + r.width / 2, y = r.top + r.height / 2;
    if (y < 0) continue;
    const top = document.elementFromPoint(x, y);
    if (!foot.contains(top)) found.push('covered: ' + part.textContent.slice(0, 30) + ' by ' + (top?.localName ?? 'nothing'));
  }
  const brand = getComputedStyle(document.documentElement).getPropertyValue('--theme-brand').trim();
  const paint = document.createElement('i'); paint.style.color = brand; document.body.append(paint); const orange = getComputedStyle(paint).color; paint.remove();
  for (const part of [foot, ...foot.querySelectorAll('site-footer, site-footer *')]) {
    const style = getComputedStyle(part);
    if ([style.color, style.backgroundColor].includes(orange) || (parseFloat(style.borderTopWidth) && style.borderTopColor === orange)) found.push('the brand colour in the footer: ' + part.localName);
  }
  if (document.documentElement.scrollWidth > wide) found.push('the page scrolls sideways');
  return [...found, ...document.querySelector('body > footer > site-footer').problems];
})()"""


def footer_checks(tab):
    """Every page ends as its layout says: with a footer at the lower end, whole and not covered, or with a status bar."""
    expect = expecting(tab)
    public = FOLDER.parent / "public"
    pages = []
    visit(tab, "index.html")
    tab.run("themes.choose('solarized-light')")  # in the example of an own theme, links may have the colour of the brand
    for file in sorted(public.rglob("*.html")):
        text = file.read_text("utf-8")
        # A view inside another program (data-host) has neither footer nor status bar; the program has its own.
        if re.match(r"<!DOCTYPE html>\s*<html(?![^>]* data-host=)[^>]* data-layout=", text):
            pages.append((file.relative_to(public).as_posix(), "<site-footer" in text, 'data-layout="presentation"' in text))
    ending = [path for path, has, slide in pages if has and not slide] + ["index.html#/brand-guide", "index.html#/gallery", "index.html#/stacked-bars"]
    for width in (390, 1280, 2560):
        tab.size(width)
        for path in ending:
            visit(tab, path)
            expect(f"{path}: the footer is complete", "document.querySelector('.ui-build')?.textContent === 'local preview' && ['minimal', 'attribution'].includes(document.querySelector('body > footer > site-footer').variant) === !document.querySelector('body > footer [data-group=resources]')")
            for choice in ("narrow", "standard", "wide", "full"):
                tab.run(f"widths.choose('{choice}')")
                tab.problems += [f"{path} at {width}, {choice}: footer: {problem}" for problem in tab.run(FOOTER_LOOK)]
            tab.run("widths.reset()")
    tab.size(1280)
    for path, has, slide in pages:
        if not has and "-panel" not in path:  # a panel has neither
            visit(tab, path)
            expect(f"{path}: a status bar, no footer", "!document.querySelector('site-footer') && document.querySelector('[data-region=status]') !== null")
    visit(tab, "patterns/presentation.html")
    expect("the slides name the work, the owner and the licence, all on the screen", "(() => { const foot = document.querySelector('.ui-slide-bar > site-footer'), text = foot.textContent; return foot.variant === 'attribution' && !foot.problems.length && ['Slides that can be read', 'cprima', 'Apache-2.0'].every((word) => text.includes(word)) && [...foot.querySelectorAll('a, span')].every((e) => e.getBoundingClientRect().right <= foot.getBoundingClientRect().right + 1) && foot.getBoundingClientRect().left + 64 >= document.querySelector('.slide-number').getBoundingClientRect().right })()")
    visit(tab, "index.html")
    expect("the order is project, resources, information, and nothing of it repeats the navigation", "[...document.querySelectorAll('body > footer h2')].map((e) => e.textContent).join() === 'Project,Resources,Information' && ![...document.querySelectorAll('body > footer a')].some((a) => [...document.querySelectorAll('site-header li a')].some((b) => a.href === b.href))")
    expect("Tab goes through every link of the footer", "(() => { const all = [...document.querySelectorAll('body > footer a')]; return all.length === 11 && all.every((a) => { a.focus(); return document.activeElement === a && a.tabIndex === 0 }) })()")

    # What the element makes of its three sources, and of trouble with them. "fetch" is replaced; the limits are the real ones.
    tab.run("""window.tryFooter = async ({ base = standard, site, page, build, attributes = '', inside = '' }) => {
      window.footerNumber = (window.footerNumber ?? 0) + 1;
      const real = window.fetch, line = console.warn, told = [], at = `https://try.example/${footerNumber}/`;
      const reply = (one, options) => typeof one === 'function' ? one(options) : Promise.resolve(one instanceof Response ? one : new Response(JSON.stringify(one)));
      window.fetch = (address, options) => { window.askedWith = options; return String(address).startsWith(at) ? reply({ base, site, build }[String(address).slice(at.length)], options) : real(address, options); };
      console.warn = (text) => told.push(text);
      const box = document.createElement('div');
      box.innerHTML = `<site-footer variant="technical" level="3" src="${at}base" ${site ? `site="${at}site"` : ''} ${build ? `build="${at}build"` : ''} ${attributes}>${page ? `<script type="application/json">${typeof page === 'string' ? page : JSON.stringify(page)}</${'script'}>` : ''}${inside}</site-footer>`;
      const site_ = window.site; window.site = {};
      document.getElementById('main').append(box);
      const foot = box.firstChild;
      await foot.ready;
      window.fetch = real; console.warn = line; window.site = site_;
      const result = { text: foot.textContent, html: foot.innerHTML, links: [...foot.querySelectorAll('a')].map((a) => a.getAttribute('href')), headings: [...foot.querySelectorAll('h3')].map((e) => e.textContent).join(), problems: foot.problems, told };
      box.remove();
      return result;
    };
    window.standard = { schemaVersion: 1, variant: 'technical', variants: {}, identity: { name: 'owner', url: 'https://o.example/', years: '2027' }, required: [], groups: {
      project: { label: 'Project', links: { source: { label: 'Source', repositoryPath: '/' }, issues: { label: 'Issues', repositoryPath: '/issues' } } },
      one: { label: 'First', links: { a: { label: 'A', href: 'https://a.example/' } } }, two: { label: 'Second', links: { b: { label: 'B', href: 'https://b.example/' } } } } };
    window.facts = (more = {}) => ({ schemaVersion: 1, repository: { visibility: 'public', url: 'https://code.example/a' }, license: { name: 'L-1', href: 'https://l.example/' }, ...more });
    window.written = '<p class="ui-footer-line"><span>written before</span></p>';
    """)

    def tried(name, given, wanted):
        expect(name, f"(async () => {{ const r = await tryFooter({given}); return {wanted}; }})()", 8)

    tried("no file of the website: the default, and the check asks for its facts", "{}", "r.headings === 'First,Second' && r.text.includes('owner') && r.problems.length === 2 && !r.told.length")
    tried("public: source and place to report", "{ site: facts() }", "r.headings === 'Project,First,Second' && r.links.slice(0, 2).join() === 'https://code.example/a,https://code.example/a/issues' && r.links.includes('https://l.example/') && !r.problems.length && askedWith.credentials === 'omit'")
    tried("private: neither, and nothing to complain about", "{ site: facts({ repository: { visibility: 'private' } }) }", "r.headings === 'First,Second' && !r.problems.length")
    tried("private but named: reported, not linked", "{ site: facts({ repository: { visibility: 'private', url: 'https://code.example/a' } }) }", "!r.html.includes('code.example') && r.problems.join().includes('private repository')")
    tried("another word than public and private: not linked, and reported", "{ site: facts({ repository: { visibility: 'maybe', url: 'https://code.example/a' } }) }", "!r.html.includes('code.example') && r.problems.join().includes('maybe')")
    tried("the page comes after the website", "{ site: facts({ note: 'from the website', groups: { one: null } }), page: { schemaVersion: 1, note: 'from the page', order: ['two'] } }", "r.headings === 'Second,Project' && r.text.includes('from the page') && !r.text.includes('from the website') && !r.problems.length")
    tried("labels are text", "{ site: facts({ groups: { one: { label: '<b>x</b>' } } }) }", "r.html.includes('&lt;b&gt;') && !r.html.includes('<b>')")
    tried("a bad link is reported, and the inherited one stays", "{ site: facts({ groups: { one: { links: { a: { href: 'javascript:alert(1)' } } } } }) }", "r.links.includes('https://a.example/') && !r.html.includes('javascript') && r.problems.length === 1 && r.told.length === 1")
    tried("JSON of the page that cannot be read: reported, the rest stays", "{ site: facts(), page: '{ not json' }", "r.headings === 'Project,First,Second' && r.problems.length === 1")
    for name, reply in (("missing", "new Response('', { status: 404 })"), ("no network", "() => Promise.reject(new TypeError('no network'))"), ("not JSON", "new Response('<html>')"),
                        ("another version", "{ schemaVersion: 2 }"), ("too large", "new Response(' '.repeat(40000) + '{}')"),
                        ("too slow", "(options) => new Promise((_, no) => options.signal.addEventListener('abort', () => no(options.signal.reason)))")):
        tried(f"default {name}: the written footer stays, one line in the console", f"{{ base: {reply}, site: facts(), inside: written }}", "r.text.includes('written before') && !r.headings && r.told.length === 1")
        tried(f"file of the website {name}: the written footer stays, and the check says so", f"{{ site: {reply}, inside: written }}", "r.text.includes('written before') && !r.headings && r.told.length === 1 && r.problems.length >= 1")
    tried("file of the website missing and nothing written: the default shows", "{ site: new Response('', { status: 404 }) }", "r.headings === 'First,Second' && r.problems.join().includes('404')")
    build = "{ version: '1.2.3', commit: '0123456789abcdef0123456789abcdef01234567', buildTime: '2027-01-01T10:00:00Z' }"
    tried("the build: version and short commit, linked for a public repository", f"{{ site: facts(), build: {build} }}", "r.text.includes('Version 1.2.3, commit 0123456') && r.links.at(-1) === 'https://code.example/a/commit/0123456789abcdef0123456789abcdef01234567'")
    tried("the build of a private repository has no link", f"{{ site: facts({{ repository: {{ visibility: 'private' }} }}), build: {build} }}", "r.text.includes('commit 0123456') && !r.html.includes('code.example')")
    tried("no build file: nothing is shown", "{ site: facts(), build: new Response('', { status: 404 }) }", "!r.html.includes('ui-build') && r.told.length === 1")
    report("footer", tab.take())

    # As it is published: the finished footer stands in the page. The tool and the browser have to write the same.
    copy, said = published_copy()
    found = [] if said.returncode == 0 else [f"tools/footer.mjs: {said.stderr.strip()}"]
    for path, has, _ in pages:
        if has and 'data-variant="' not in (copy / path).read_text("utf-8"):
            found.append(f"{path}: no finished footer was written")
    report("footer written by the tool", found)
    bare = "(() => { const foot = document.querySelector('body > footer > site-footer'); const copy = foot.cloneNode(true); copy.querySelector('.ui-build')?.remove(); return foot.dataset.variant + copy.innerHTML.trim().replace(/\\s+/g, ' ').replace(/ (?=<\\/p>)/g, ''); })()"
    for path in ("index.html", "patterns/landing-product.html", "patterns/minimal.html", "patterns/presentation.html"):
        tab.send("Emulation.setScriptExecutionDisabled", value=True)
        tab.send("Page.navigate", url=f"{ADDRESS}published/{path}")
        expect(f"{path} without JavaScript: owner, licence and links are there to read", "(() => { const foot = document.querySelector('body > footer'); return document.readyState === 'complete' && foot && !foot.querySelector('.ui-build') && ['cprima', 'Apache-2.0'].every((word) => foot.innerText.includes(word)) && foot.checkVisibility() })()", 10)
        if path == "index.html":
            expect("without JavaScript: contact, Impressum and privacy, too", "['Contact', 'Impressum', 'Privacy', 'Source repository', 'Brand guide'].every((word) => document.querySelector('body > footer').innerText.includes(word))")
        before = tab.run(bare)
        tab.send("Emulation.setScriptExecutionDisabled", value=False)
        visit(tab, f"published/{path}")
        expect(f"{path}: read", "document.querySelector('.ui-build') !== null")
        after = tab.run(bare)
        if before != after:
            at = next((i for i, (a, b) in enumerate(zip(before, after)) if a != b), min(len(before), len(after)))
            tab.problems.append(f"{path}: the tool and the browser write different footers: {before[at - 30:at + 60]!r} and {after[at - 30:at + 60]!r}")
    report("footer without JavaScript", tab.take())
    print(len(ending), "pages end with a footer", flush=True)


def brand_icon_checks():
    """The name of the icon stands in one source; no file of the paid edition lies in either repository."""
    found = []
    folders = [FOLDER.parent] + ([assets_folder.parent] if assets_folder else [])
    made = ("public/ui/", "public/brand.md", "public/llms.txt", "public/tokens.json", "public/text/")
    sources = []
    for folder in folders:
        listed = subprocess.run(["git", "-C", folder, "ls-files", "--cached", "--others", "--exclude-standard"], capture_output=True, text=True, check=True).stdout.splitlines()
        for name in listed:
            file = folder / name
            if not file.is_file():
                continue
            if re.search(r"fa-(?:light|thin|duotone|sharp|jelly|slab|whiteboard|notdog|etch|chisel|thumbprint)", file.name) or re.search(r"webawesome-pro|fontawesome-pro", name):
                found.append(f"{name} looks like a file of the paid edition")
            if file.suffix in (".ts", ".js", ".mjs", ".css", ".html", ".json", ".md", ".txt", ".yml", ".py"):
                text = file.read_text("utf-8", errors="replace")
                if re.search(r"(?:Font|Web) Awesome Pro [\d.]+ by|kit\.(?:fontawesome|webawesome)\.com/[0-9a-f]{8,}", text):
                    found.append(f"{name} contains the paid edition or the address of a kit")
                if BRAND["name"] in text and not name.startswith(made):
                    sources.append(name)
    if assets_folder and sources != ["src/ui/brand.json"]:
        found.append(f"the name of the icon stands in {sources}, and not only in src/ui/brand.json")
    report("icon", found)


def press_checks(tab):
    """What depends on the width, and on real keys."""
    expect = expecting(tab)
    tab.size(390)
    tab.open("event-timeline", True)
    expect("on a phone the events stand below each other", "new Set([...document.querySelectorAll('#timeline-across .ui-timeline > li')].map((e) => Math.round(e.getBoundingClientRect().top))).size === 5", 3)
    tab.open("diagram", True)
    expect("on a phone the diagram moves in its own frame", "(() => { const e = document.querySelector('#diagram .ui-wide-picture'); return e.scrollWidth > e.clientWidth && e.tabIndex === 0 && document.documentElement.scrollWidth <= innerWidth })()")
    for page, least in (("crossword", 28), ("sudoku", 28), ("word-search", 26)):
        tab.open(page, True)
        expect(f"{page}: cells are large enough for a finger", f"[...document.querySelectorAll('.ui-cell, .ui-letters button')].every((e) => e.getBoundingClientRect().width >= {least})")
    report("press on a phone", tab.take())
    tab.size(1440)
    tab.open("sudoku", True)
    tab.run("document.querySelector('#sudoku-first input').focus()")
    before = tab.run("document.activeElement.ariaLabel")
    tab.key("ArrowDown", 40)
    after = tab.run("document.activeElement.ariaLabel")
    if before.split(",")[1] != after.split(",")[1] or before == after:
        tab.problems.append(f"the arrow down leads from {before} to {after}")
    tab.open("word-search", True)
    tab.run("document.querySelector('.ui-letters button').focus()")
    tab.key("ArrowRight", 39)
    tab.enter()
    expect("arrow and Enter choose a letter", "document.activeElement.ariaLabel.endsWith('row 1, column 2') && document.activeElement.ariaPressed === 'true'")
    tab.open("crossword", True)
    tab.run("document.querySelector('#cross .ui-clue').click()")
    tab.send("Input.insertText", text="a")
    expect("a typed letter becomes a capital, and the next cell is ready", "[...document.querySelectorAll('#cross input')].filter((e) => e.value === 'A').length === 1 && document.activeElement.value === ''")
    tab.size(1000)
    time.sleep(.3)
    expect("what was filled in stays when the window changes", "[...document.querySelectorAll('#cross input')].filter((e) => e.value === 'A').length === 1")
    tab.size(1440)
    report("press", tab.take())


# What holds for every view inside another program. The icons in a row are as high as the row, 22 pixels, as in the editor itself.
SOUND = """(() => {
      const found = contrastProblems(), root = document.documentElement;
      if (root.scrollWidth > innerWidth) found.push('scrolls sideways');
      if (root.scrollHeight > innerHeight && !document.querySelector('editor-report')) found.push('the window scrolls, not the content');
      const ids = [...document.querySelectorAll('[id]')].map((e) => e.id);
      if (new Set(ids).size !== ids.length) found.push('an id stands there twice');
      for (const e of document.querySelectorAll('body *')) {
        if (!e.checkVisibility() || e.closest('option, script')) continue;
        if ([...e.childNodes].some((n) => n.nodeType === 3 && n.data.trim()) && parseFloat(getComputedStyle(e).fontSize) < 12) found.push('text smaller than 12 pixels: ' + e.textContent.slice(0, 30));
        if (e.matches('button, input, select')) { const b = e.getBoundingClientRect(); if (b.height < (e.matches('.records-icon') ? 22 : 24) || b.width < (e.matches('.records-icon') ? 22 : 24)) found.push('too small to hit: ' + (e.ariaLabel ?? e.textContent)); if (!(e.textContent.trim() || e.labels?.length || e.ariaLabel)) found.push('a control without a name'); }
      }
      if (document.querySelector('site-header, site-footer, width-switcher, theme-switcher')) found.push('a part of the websites in a panel');
      return [...new Set(found)];
    })()"""


VIEWS = {"sidebar-tree": "tree", "sidebar-list": "list", "panel-table": "table", "editor-report": None}


def editor_checks(tab):
    """The four small layouts for VS Code: every size, theme and state; keys; the state that is given back; being dragged."""
    expect = expecting(tab)
    count = 0

    def view(path, fresh=True):
        if fresh:
            tab.run("try { sessionStorage.clear() } catch { /* about:blank has none */ }")
        tab.send("Page.navigate", url="about:blank")
        tab.send("Page.navigate", url=f"{ADDRESS}patterns/{path}")
        if not tab.until("document.documentElement?.dataset.ready !== undefined", 20):
            tab.problems.append("the view was not ready within 20 seconds")

    reach = """(() => {
      const list = document.querySelector('.records-list'), root = document.querySelector('editor-records'), found = [];
      if (list?.isConnected) {
        const b = list.getBoundingClientRect(), row = list.querySelector('[data-id]').getBoundingClientRect();
        if (b.height < 22 || row.bottom < b.top || row.top > b.bottom) found.push('no row can be seen');
        if (b.bottom > innerHeight + 1) found.push('the list ends below the window');
        if (list.scrollWidth > list.clientWidth) found.push('the list moves sideways');
      }
      const box = document.querySelector('.ui-filter-line input')?.getBoundingClientRect();
      if (list?.isConnected && (!box || box.width < 60 || box.bottom > innerHeight)) found.push('the filter cannot be used');
      const name = document.querySelector('editor-records, editor-report').dataset.state;
      if (name !== (new URLSearchParams(location.search).get('state'))) found.push('the state is ' + name);
      return found;
    })()"""
    for layout in VIEWS:
        for host in ("light", "dark", "contrast"):
            for state in ("filled", "loading", "empty", "error"):
                view(f"{layout}.html?host={host}&state={state}")
                for width in (170, 300, 400, 700, 1000):
                    for height in (77, 250, 480):
                        tab.size(width, height)
                        count += 1
                        tab.problems += [f"{layout}, {host}, {state}, {width} x {height}: {one}" for one in tab.run(SOUND) + tab.run(reach)]
                if state == "filled" and VIEWS[layout]:
                    tab.size(300, 480)
                    tab.run("document.querySelectorAll('[data-id]')[2].click()")
                    tab.problems += [f"{layout}, {host}, chosen: {one}" for one in tab.run(SOUND)]
    report("views for VS Code", tab.take())

    chosen = "document.querySelector('[data-id][aria-selected=true]')"
    seen = f"(() => {{ const e = {chosen}?.getBoundingClientRect(), b = document.querySelector('.records-list').getBoundingClientRect(); return Boolean(e) && e.top >= b.top - 1 && e.bottom <= b.bottom + 1 }})()"
    for layout, form in VIEWS.items():
        if not form:
            continue
        tab.size(300, 480)
        view(f"{layout}.html")
        tab.run("window.said = []; for (const n of ['editor-select', 'editor-open', 'editor-action']) document.addEventListener(n, (e) => said.push([n, e.detail]))")
        expect(f"{layout}: one row is the stop of Tab", "document.querySelectorAll('[data-id][tabindex=\"0\"]').length === 1")
        tab.run("document.querySelector('.ui-filter-line input').focus()")
        for _ in range(8):
            tab.key("Tab", 9)
            if tab.run("document.activeElement.matches('[data-id]')"):
                break
        expect(f"{layout}: Tab leads from the filter to the rows", "document.activeElement.matches('[data-id]')")
        tab.key("ArrowDown", 40)
        tab.key("ArrowDown", 40)
        expect(f"{layout}: arrows choose, and say so", f"document.activeElement === {chosen} && document.activeElement === document.querySelectorAll('[data-id]')[2] && said.at(-1)[0] === 'editor-select'")
        tab.key("Tab", 9)
        expect(f"{layout}: Tab goes on to the actions of the row, which have names", f"document.activeElement.closest('[data-id]') === {chosen} && document.activeElement.checkVisibility() && document.activeElement.ariaLabel.startsWith('Open in the editor: ') && {chosen}.querySelectorAll('button').length === 3")
        tab.key("Tab", 9)
        tab.enter()
        expect(f"{layout}: Enter on an action runs it for this row", f"said.at(-1)[0] === 'editor-action' && said.at(-1)[1].action === 'copy' && said.at(-1)[1].id === {chosen}.dataset.id")
        tab.key("Escape", 27)
        expect(f"{layout}: Esc goes back to the row", f"document.activeElement === {chosen}")
        tab.enter()
        expect(f"{layout}: Enter opens the place in the code", "said.at(-1)[0] === 'editor-open' && typeof said.at(-1)[1].path === 'string'")
        tab.key("End", 35)
        expect(f"{layout}: End leads to the last, in sight", f"{chosen} === [...document.querySelectorAll('[data-id]')].at(-1) && {seen}")
        # dragged from the side bar to the panel, into the editor, and back: only the size changes
        kept = tab.run(f"{chosen}.dataset.id")
        for width, height in ((700, 250), (1000, 77), (700, 480), (170, 480), (300, 77), (300, 480)):
            tab.size(width, height)
            time.sleep(.1)
            expect(f"{layout}: dragged to {width} x {height}, the row stays chosen, in sight, with the keyboard", f"{chosen}?.dataset.id === '{kept}' && {seen} && document.activeElement === {chosen}")
        # the editor throws the content away, and gives the state back
        tab.run("(() => { const e = document.querySelector('.ui-filter-line input'); e.value = 'file'; e.dispatchEvent(new Event('input')); document.querySelectorAll('[data-id]')[4].click(); document.querySelector('.records-list').scrollTop = 40; })()")
        time.sleep(.3)
        before = tab.run("JSON.stringify(document.querySelector('editor-records').state)")
        view(f"{layout}.html", fresh=False)
        after = tab.run("JSON.stringify(document.querySelector('editor-records').state)")
        if before != after or '"filter":"file"' not in after or '"scroll":40' not in after:
            tab.problems.append(f"{layout}: the state is {after}, and was {before}")
        expect(f"{layout}: filter, choice and place in the list are back on the screen", f"document.querySelector('.ui-filter-line input').value === 'file' && Boolean({chosen}) && document.querySelector('.records-list').scrollTop === 40")
        view(f"{layout}.html")
        tab.run("document.querySelector('.ui-filter-line input').focus()")
        tab.send("Input.insertText", text="name ==")
        expect(f"{layout}: a filter that is not finished says so, and the rows stay", "document.querySelector('.ui-filter-error').checkVisibility() && document.querySelector('.ui-filter-error').textContent.length > 5 && document.querySelectorAll('[data-id]').length > 20")
        tab.run("(() => { const e = document.querySelector('.ui-filter-line input'); e.value = 'name == \"no such name\"'; e.dispatchEvent(new Event('input')); })()")
        expect(f"{layout}: nothing fits, and the way back is there", "document.querySelector('.records-list').textContent.includes('No entry fits')")
        tab.run("document.querySelector('.records-list .records-main').click()")
        expect(f"{layout}: the way back works", "document.querySelectorAll('[data-id]').length > 20 && document.activeElement.matches('.ui-filter-line input')")
        tab.run("document.querySelector('[aria-haspopup]').focus()")
        tab.enter()
        expect(f"{layout}: the menu opens with the keyboard on its first entry, inside the view", "document.activeElement.role === 'menuitem' && (() => { const b = document.querySelector('.records-menu').getBoundingClientRect(); return b.left >= 0 && b.right <= innerWidth && b.bottom <= innerHeight })()")
        tab.key("Escape", 27)
        expect(f"{layout}: Esc closes it", "!document.querySelector('.records-menu').matches(':popover-open') && document.activeElement.ariaHasPopup === 'menu'")
        expect(f"{layout}: the roles that a screen reader needs", f"document.querySelector('.records-list').role === '{'treegrid' if form == 'tree' else 'grid'}' && document.querySelector('.records-list').ariaLabel && [...document.querySelectorAll('[data-id]')].every((e) => e.role === 'row' && e.ariaSelected)")
        tab.run("document.body.classList.add('vscode-using-screen-reader')")
        expect(f"{layout}: with a screen reader the actions are always there", "document.querySelectorAll('[data-id]')[6].querySelector('button').checkVisibility()")
        view(f"{layout}.html?state=loading")
        tab.run("document.body.classList.add('vscode-reduce-motion')")
        expect(f"{layout}: nothing moves for who does not want it", "getComputedStyle(document.querySelector('.records-running')).animationName === 'none'")
        expect(f"{layout}: who is waiting is told", "document.querySelector('.records-body').ariaBusy === 'true' && document.querySelector('.records-loading').role === 'status'")
        for state in ("empty", "error"):
            view(f"{layout}.html?state={state}")
            expect(f"{layout}, {state}: one main button", "document.querySelectorAll('.records-body .records-main').length === 1")
            tab.run("document.querySelector('.records-body .records-main').click()")
            if not tab.until("document.querySelectorAll('[data-id]').length > 20", 5):
                tab.problems.append(f"{layout}, {state}: the button does not lead on")
        report(layout, tab.take())

    tab.size(300, 480)
    view("sidebar-tree.html")
    tab.run("document.querySelectorAll('[data-id]')[2].click()")
    tab.key("ArrowLeft", 37)
    tab.key("ArrowLeft", 37)
    expect("tree: left goes to the entry above, then closes it", f"{chosen}.ariaExpanded === 'false' && {chosen}.ariaLevel === '2' && document.activeElement === {chosen}")
    tab.key("ArrowRight", 39)
    tab.key("ArrowRight", 39)
    expect("tree: right opens it, then goes into it", f"{chosen}.ariaLevel === '3'")
    tab.run("document.querySelector('.records-actions button').click()")
    expect("tree: what is chosen is still visible after everything was closed", f"Boolean({chosen}) && document.querySelectorAll('[data-id]').length < 60")
    for key, code, sign in (("ArrowUp", 38, "<"), ("ArrowDown", 40, "===")):
        tab.run("document.querySelector('.records-divider').focus()")
        tab.key(key, code)
        expect(f"the divider moves with {key}", f"Number(document.querySelector('.records-divider').ariaValueNow) {sign} 50")
    box = tab.run("(() => { const b = document.querySelector('.records-divider').getBoundingClientRect(); return [b.left + 50, b.top + 2] })()")
    tab.send("Input.dispatchMouseEvent", type="mousePressed", x=box[0], y=box[1], button="left", clickCount=1)
    tab.send("Input.dispatchMouseEvent", type="mouseMoved", x=box[0], y=box[1] - 80, button="left")
    tab.send("Input.dispatchMouseEvent", type="mouseReleased", x=box[0], y=box[1] - 80, button="left", clickCount=1)
    expect("and with the pointer", "Number(document.querySelector('.records-divider').ariaValueNow) < 40")
    tab.size(700, 250)
    view("panel-table.html")
    names = "[...document.querySelectorAll('[data-id] [data-column=line]')].map((e) => e.textContent)"
    for turn, sign in (("up", "<="), ("down", ">=")):
        tab.run("[...document.querySelectorAll('.records-columns button')].at(-1).click()")
        expect(f"table: the head of a column sorts numbers, {turn}, with the unknown ones last", f"(() => {{ const all = {names}, known = all.filter((e) => e !== '–').map(Number); return all.indexOf('–') === known.length && known.every((n, i) => !i || known[i - 1] {sign} n) && document.activeElement.parentElement.ariaSort !== 'none' }})()")
    expect("table: the details stand beside it", "document.querySelector('.records-details').getBoundingClientRect().left > document.querySelector('.records-list').getBoundingClientRect().right")
    tab.size(300, 480)
    expect("narrow: below it, and the columns are gone", "document.querySelector('.records-details').getBoundingClientRect().top > document.querySelector('.records-list').getBoundingClientRect().bottom && !document.querySelector('.records-columns').checkVisibility()")
    tab.size(700, 77)
    expect("lowest panel: the filter stands in the title row", "document.querySelector('.ui-filter-line input').getBoundingClientRect().top < 10 && document.querySelector('.records-head').getBoundingClientRect().height < 32")
    view("editor-report.html")
    tab.run("window.opened = []; document.addEventListener('editor-open', (e) => opened.push(e.detail)); document.querySelector('.editor-findings button').click()")
    expect("report: a finding leads to file and line", "typeof opened[0].path === 'string' && opened[0].line === 12")
    report("the rest of the views", tab.take())

    # ---- the page around a view: the switches change the size, and the view keeps what was chosen
    tab.size(1440)
    tab.open("sidebar-tree", True)
    inner = "document.querySelector('editor-frame iframe').contentDocument"
    if not tab.until(f"{inner}?.documentElement?.dataset.ready !== undefined && {inner}.querySelectorAll('[data-id]').length > 20", 20):
        tab.problems.append("the view in the page did not come")
    tab.run(f"{inner}.querySelectorAll('[data-id]')[5].click()")
    kept = tab.run(f"{inner}.querySelector('[data-id][aria-selected=true]').dataset.id")
    for which, value in ((0, "panel"), (1, "170"), (2, "77"), (3, "contrast"), (0, "editor"), (0, "side")):
        tab.run(f"(() => {{ const e = document.querySelectorAll('editor-frame select')[{which}]; e.value = '{value}'; e.dispatchEvent(new Event('change')); }})()")
        time.sleep(.2)
        expect(f"page: {value}, and the entry stays chosen", f"{inner}.querySelector('[data-id][aria-selected=true]')?.dataset.id === '{kept}'")
    report("the frame of the editor", tab.take())
    print(count, "views looked at", flush=True)


def git_checks(tab):
    """The history of commits: choosing, the line of ancestry, the filter that removes nothing, the address, every width, and 1000 commits."""
    expect = expecting(tab)
    history = "document.getElementById('history')"
    row = "document.querySelector('#history [aria-selected=true]')"
    for width, parts in ((1440, 5), (820, 5), (390, 1)):
        tab.size(width)
        visit(tab, "index.html#/git-graph")
        tab.until(f"{history}?.dataset.state === 'drawn'", 20)
        expect(f"{width}: forty commits, each with a dot", "document.querySelectorAll('#history .ui-commits-row').length === 40 && document.querySelectorAll('#history [data-dot]').length === 40")
        expect(f"{width}: {parts} things stand in a row", f"(() => {{ const shown = [...document.querySelector('#history .ui-commits-row').children].filter((e) => e.checkVisibility()).length + {1 if parts == 5 else 0}; return shown {'>= 4' if parts == 5 else '=== 1'} }})()")
        expect(f"{width}: every dot stands in the middle of its row", "(() => { const dots = [...document.querySelectorAll('#history [data-dot]')], rows = [...document.querySelectorAll('#history .ui-commits-row')]; return dots.every((e, at) => { const a = e.getBoundingClientRect(), b = rows[at].getBoundingClientRect(); return Math.abs(a.top + a.height / 2 - b.top - b.height / 2) < 1; }); })()")
        expect(f"{width}: the lines do not run into the words", "(() => { const end = document.querySelector('#history .ui-commits-lines').getBoundingClientRect().right; return [...document.querySelectorAll('#history .message')].slice(1).every((e) => e.getBoundingClientRect().left >= end) && Math.max(...[...document.querySelectorAll('#history [data-dot]')].map((e) => e.getBoundingClientRect().right)) <= end; })()")
        expect(f"{width}: nothing scrolls sideways", "document.documentElement.scrollWidth <= innerWidth && document.querySelector('#history .ui-commits-list').scrollWidth <= document.querySelector('#history .ui-commits-list').clientWidth")
    tab.size(1440)
    visit(tab, "index.html#/git-graph")
    tab.until(f"{history}?.dataset.state === 'drawn'", 20)
    tab.run("window.chosen = []; document.addEventListener('ui-commit', (e) => chosen.push(e.detail.id)); document.querySelector('#history .ui-commits-row').focus()")
    for key, code in (("ArrowDown", 40), ("ArrowDown", 40)):
        tab.key(key, code)
    expect("arrows choose, say so, and keep the keyboard", f"document.activeElement === {row} && {row} === document.querySelectorAll('#history .ui-commits-row')[2] && chosen.at(-1) === {row}.dataset.commit")
    expect("the chosen commit stands in the address", f"new URL(location.href).searchParams.get('commit') === {row}.dataset.commit.slice(0, 7)")
    tab.key("ArrowRight", 39)
    expect("right leads to the parent", f"{history}.data.commits.find(({{ id }}) => id === chosen.at(-2)).parents[0] === {row}.dataset.commit")
    tab.key("ArrowLeft", 37)
    expect("left leads back to a child", f"{history}.data.commits.find(({{ id }}) => id === {row}.dataset.commit).parents.includes(chosen.at(-2))")
    tab.key("End", 35)
    expect("End leads to the oldest, in sight; its parent is not in the file", f"{row} === [...document.querySelectorAll('#history .ui-commits-row')].at(-1) && {row}.getBoundingClientRect().bottom <= document.querySelector('.ui-commits-list').getBoundingClientRect().bottom && document.querySelector('.ui-commits-details').textContent.includes('is not in this file')")
    tab.key("Home", 36)
    expect("Home leads to the newest, not below the heads", f"{row} === document.querySelector('#history .ui-commits-row') && {row}.getBoundingClientRect().top >= document.querySelector('.ui-commits-heads').getBoundingClientRect().bottom - 1")
    merge = f"{history}.data.commits.find(({{ parents }}) => parents.length === 4)"
    tab.run(f"{history}.selected = {merge}.id")
    expect("the merge of four: whole message, four parents as links, one child", "(() => { const e = document.querySelector('.ui-commits-details'); return e.textContent.includes('Three branches in one step') && e.textContent.includes('Parents: 4') && e.querySelectorAll('a').length === 5 })()")
    tab.run("document.querySelectorAll('.ui-commits-details a')[1].focus()")
    tab.enter()
    expect("Enter on a parent goes there", f"{row}.dataset.commit === {merge}.parents[1] && document.activeElement === {row}")
    line = "[...document.querySelectorAll('#history .ui-commits-row[data-line]')].map((e) => e.dataset.commit)"
    truth = f"(() => {{ const all = new Map({history}.data.commits.map((e) => [e.id, e.parents])), found = new Set(), go = (id) => {{ if (all.has(id) && !found.has(id)) {{ found.add(id); all.get(id).forEach(go); }} }}; go(%s); return [...found].sort().join() }})()"
    expect("the line shows everything the chosen commit builds on, and nothing else", f"{line}.sort().join() === {truth % (row + '.dataset.commit')}")
    tab.run(f"{row}.scrollIntoView({{ block: 'center' }})")
    place = tab.run("(() => { const b = document.querySelector('#history [aria-selected=true]').previousElementSibling.getBoundingClientRect(); return [b.left + 300, b.top + 8] })()")
    tab.send("Input.dispatchMouseEvent", type="mouseMoved", x=place[0], y=place[1])
    under = f"document.elementFromPoint({place[0]}, {place[1]}).closest('[data-commit]').dataset.commit"
    expect("under the pointer it shows the line of that commit", f"{line}.sort().join() === {truth % under}")
    tab.send("Input.dispatchMouseEvent", type="mouseMoved", x=5, y=5)
    expect("and then the chosen one again", f"{line}.sort().join() === {truth % (row + '.dataset.commit')}")
    for text, test in (("author == \"Wren Hollis\"", "e.author === 'Wren Hollis'"), ("ref ~ v1", "e.refs?.some((r) => r.name.includes('v1'))"), ("date ~ 2026-10", "e.date.includes('2026-10')"), ("day >= 20261101", "e.date >= '2026-11-01'"), ("parents > 1", "e.parents.length > 1"), ("calendar", "/calendar/i.test(JSON.stringify(e))")):
        tab.run(f"(() => {{ const e = document.querySelector('#history input'); e.value = {json.dumps(text)}; e.dispatchEvent(new Event('input')); }})()")
        if wrong := tab.run("document.querySelector('#history .ui-filter-error').textContent"):
            tab.problems.append(f"{text}: {wrong}")
        expect(f"{text}: what does not fit is quiet, and nothing is gone", f"(() => {{ const fit = {history}.data.commits.filter((e) => {test}).map((e) => e.id), quiet = [...document.querySelectorAll('#history .ui-commits-row[data-out]')].map((e) => e.dataset.commit); return fit.length > 0 && fit.length + quiet.length === 40 && !quiet.some((id) => fit.includes(id)) && document.querySelectorAll('#history .ui-commits-lines path').length === {history}.data.commits.reduce((n, e) => n + e.parents.length, 0) }})()")
    expect("the filter stands in the address", "new URL(location.href).searchParams.get('commits') === 'calendar'")
    tab.problems += tab.run("contrastProblems()")
    address = tab.run("location.pathname.split('/').at(-1) + location.search + location.hash")
    number = tab.run(f"{row}.dataset.commit")
    visit(tab, address)
    tab.until(f"{history}?.dataset.state === 'drawn'", 20)
    expect("the address brings back commit and filter", f"{row}?.dataset.commit === '{number}' && document.querySelector('#history input').value === 'calendar'")
    tab.run("location.hash = '#/dictionary'")
    tab.until("document.documentElement.dataset.ready === 'dictionary'", 20)
    expect("another page does not inherit them", "location.search === ''")
    report("git graph", tab.take())

    visit(tab, "index.html#/git-graph")
    tab.until(f"{history}?.dataset.state === 'drawn'", 20)
    took = tab.run("""(async () => {
      const data = structuredClone(document.getElementById('history').data.commits), many = [];
      for (let round = 0; round < 25; round++) for (const one of data) many.push({ ...one, id: one.id.slice(0, 30) + round, refs: round ? [] : one.refs ?? [], parents: one.parents.map((id) => data.some((e) => e.id === id) ? id.slice(0, 30) + round : round < 24 ? data[0].id.slice(0, 30) + (round + 1) : id) });
      const view = document.getElementById('history'), start = performance.now();
      view.data = { contract: 'commits/1', title: 'A thousand', commits: many };
      view.getBoundingClientRect();
      const drawn = performance.now() - start;
      await new Promise((done) => requestAnimationFrame(() => setTimeout(done)));
      const again = performance.now(); view.selected = many[5].id; view.getBoundingClientRect();
      const chosen = performance.now() - again, rows = view.querySelectorAll('.ui-commits-row'), near = performance.now();
      for (let at = 6; at < 16; at++) { rows[at].dispatchEvent(new MouseEvent('mouseover', { bubbles: true })); view.getBoundingClientRect(); }
      return [rows.length, Math.round(drawn), Math.round(chosen), Math.round((performance.now() - near) / 10)];
    })()""")
    if took[0] != 1000 or took[1] > 1000 or took[2] > 200 or took[3] > 50:
        tab.problems.append(f"a thousand commits: {took}")
    print(f"  {took[0]} commits drawn in {took[1]} ms; choosing one, with its line: {took[2]} ms; the pointer from row to row: {took[3]} ms", flush=True)
    tab.run("document.getElementById('history').data = { contract: 'commits/1', title: 'T', commits: [{ id: 'a', parents: [], message: 'M', author: 'A', date: 'soon' }] }")
    expect("wrong data is refused, with the place", "document.querySelector('#history [role=alert]').textContent.includes('commits[0].date')")
    report("git graph, a thousand commits", tab.take())

    for host in ("light", "dark", "contrast"):
        tab.send("Page.navigate", url="about:blank")
        tab.send("Page.navigate", url=f"{ADDRESS}patterns/git-graph-view.html?host={host}")
        if not tab.until("document.documentElement?.dataset.ready !== undefined", 20):
            tab.problems.append("the view was not ready within 20 seconds")
        tab.run("document.querySelectorAll('.ui-commits-row')[5].click()")
        for width, height in ((170, 480), (300, 250), (300, 480), (400, 480), (700, 250), (1000, 480)):
            tab.size(width, height)
            tab.problems += [f"{host}, {width} x {height}: {one}" for one in tab.run(SOUND)]
            expect(f"{host}, {width} x {height}: a row can be seen", "document.querySelector('.ui-commits-row').getBoundingClientRect().bottom < innerHeight")
    report("git graph in VS Code", tab.take())


def panel_checks(tab):
    """The two layouts inside other programs: every state and every scheme at three widths, the keyboard, and what they ask for."""
    expect = expecting(tab)

    def panel(path):
        tab.send("Page.navigate", url="about:blank")
        tab.send("Page.navigate", url=f"{ADDRESS}patterns/{path}")
        if not tab.until("document.documentElement?.dataset.ready !== undefined", 20):
            tab.problems.append("the panel was not ready within 20 seconds")

    sound = SOUND
    count = 0
    for path, name, looks, states in (("studio-panel.html", "scheme", ("light", "dark", "contrast", "contrast-light"), ("idle", "loading", "unknown", "empty", "failed", "partly", "messages")),
                                      ("editor-panel.html", "host", ("light", "dark", "contrast"), ("ready", "loading", "empty", "failed", "broken")),
                                      ("editor-panel.html", "host", ("light", "dark", "contrast"), ("ready&view=tree", "ready&view=source", "ready&filter=oak")),
                                      ("editor-report.html", "host", ("light", "dark", "contrast"), ("ready",))):
        for look in looks:
            for state in states:
                panel(f"{path}?{name}={look}&state={state}")
                for width in (300, 420, 700):
                    tab.size(width, 560)
                    count += 1
                    tab.problems += [f"{path}, {look}, {state}, {width}: {one}" for one in tab.run(sound)]
    report("panels", tab.take())

    # ---- the panel in UiPath Studio
    tab.size(300, 560)
    panel("studio-panel.html?state=messages")
    expect("the order from top to bottom", "(() => { const top = (s) => document.querySelector(s).getBoundingClientRect().top; return top('.panel-bar') < top('.panel-body') && top('.panel-body') < top('.panel-messages') && top('.panel-messages') < top('.panel-foot') && Math.abs(document.querySelector('.panel-foot').getBoundingClientRect().bottom - innerHeight) <= 1 })()")
    expect("the brand colour is in the bar, with white text, and nowhere below", "(() => { const bar = getComputedStyle(document.querySelector('.panel-bar')); return bar.backgroundColor === 'rgb(203, 75, 22)' && bar.color === 'rgb(255, 255, 255)' && ![...document.querySelectorAll('studio-panel > :not(.panel-bar), studio-panel > :not(.panel-bar) *')].some((e) => { const s = getComputedStyle(e); return [s.color, s.backgroundColor].includes('rgb(203, 75, 22)') }) })()")
    expect("messages take at most 30 % of the height, and scroll", "(() => { const e = document.querySelector('.panel-messages'); return e.getBoundingClientRect().height <= innerHeight * .3 + 1 && e.scrollHeight > e.clientHeight })()")
    expect("an empty strip has no height", "document.querySelector('.panel-problem').getBoundingClientRect().height === 0")
    expect("version and supported versions are whole", "(() => { const e = document.querySelector('.panel-version'); return e.scrollWidth <= e.clientWidth + 1 && e.textContent === 'v1.4.0 · supports 2025.10, 2026.4' })()")
    tab.run("window.gone = []; document.addEventListener('panel-dismiss', (e) => gone.push(e.detail.id)); document.querySelector('.panel-message button').focus()")
    tab.enter()
    expect("Enter closes a message, says which, and the next one has the keyboard", "gone.join() === 'version' && document.querySelectorAll('.panel-message').length === 2 && document.activeElement.ariaLabel === 'Close: Two rules were left out'")
    panel("studio-panel.html?state=partly")
    expect("partly read: cut in the line, whole in the tooltip, and no strip", "(() => { const e = document.querySelector('.panel-state'); return e.scrollWidth > e.clientWidth && e.title.startsWith('31 of 35 files read: 4 files') && document.querySelector('.panel-problem').hidden })()")
    panel("studio-panel.html?state=unknown")
    expect("without a total there is no percentage and no way to cancel", "document.querySelector('.panel-state').textContent === 'Reading files… 1,230 so far' && document.querySelector('[data-action=cancel]').hidden && document.querySelector('.panel-body').ariaBusy === 'true'")
    panel("studio-panel.html?state=failed")
    expect("a failed read offers Retry and Copy diagnostics", "[...document.querySelectorAll('.panel-problem button')].map((e) => e.textContent).join() === 'Retry,Copy diagnostics' && document.querySelector('.panel-problem').getAttribute('role') === 'alert'")
    tab.run("document.querySelector('[data-action=retry]').focus()")
    tab.enter()
    expect("Retry reads, the strip goes, and the keyboard is not lost", "document.querySelector('.panel-problem').hidden && document.activeElement !== document.body")
    expect("at the end the findings are there", "document.querySelectorAll('.panel-list > li').length === 25 && document.querySelector('.panel-state').textContent === 'Read 35 files just now'", 8)
    tab.run("document.querySelector('[data-action=reload]').click()")
    expect("while it reads it can be cancelled", "!document.querySelector('[data-action=cancel]').hidden")
    tab.run("document.querySelector('[data-action=cancel]').focus()")
    tab.enter()
    expect("Cancel stops it", "/^Cancelled after \\d+ files$/.test(document.querySelector('.panel-state').textContent) && document.querySelector('[data-action=cancel]').hidden && document.activeElement !== document.body")
    panel("studio-panel.html")
    tab.run("(() => { const at = (id) => document.getElementById(id); at('kind').value = 'error'; at('kind').dispatchEvent(new Event('change')); })()")
    expect("the filter", "(() => { const all = [...document.querySelectorAll('.panel-sign')]; return all.length > 0 && all.every((e) => e.textContent === 'Error') && /^\\d+ of 142$/.test(document.getElementById('count').textContent) })()")
    report("panel in UiPath Studio", tab.take())

    # ---- the view in VS Code
    tab.size(700, 560)
    panel("editor-panel.html")
    at = "(n) => document.querySelectorAll('[role=treeitem]')[n]"
    expect("one way into the tree with Tab", "document.querySelectorAll('[role=treeitem][tabindex=\"0\"]').length === 1")
    expect("another file is closed at first", "document.querySelector('.editor-frame').ariaExpanded === 'false'")
    tab.run("document.querySelector('[role=treeitem]').focus()")
    for key, code in (("ArrowDown", 40), ("ArrowDown", 40), ("ArrowRight", 39)):
        tab.key(key, code)
    expect("arrows choose, and open another file", "document.activeElement.dataset.step === 's1.1.2' && document.activeElement.ariaSelected === 'true' && document.activeElement.ariaExpanded === 'true'")
    expect("a chosen step has the colour of the editor for it, also when it opens a file", "getComputedStyle(document.querySelector('[aria-selected=true] > .editor-head')).backgroundColor === 'rgb(207, 227, 245)'")
    expect("its content starts at the left again", f"(() => {{ const left = (e) => e.getBoundingClientRect().left; const frame = document.querySelector('[data-step=\"s1.1.2\"]'); return left(frame.querySelector('[role=treeitem]')) - left(frame) <= 11 }})()")
    tab.run("window.opened = []; document.addEventListener('editor-open', (e) => opened.push(e.detail.path))")
    tab.key("Enter", 13)
    expect("Enter asks the editor for the file", "opened.join() === 'Prices/Load.flow'")
    deep = "s2.1.1.1.1.1.1.2.2"
    tab.run(f"document.querySelector('editor-view').selected = '{deep}'")
    for way in ("tree", "rows"):
        tab.run(f"document.querySelector('[data-way={way}]').click()")
        expect(f"{way}: the chosen step stays, and is in view", f"(() => {{ const e = document.querySelector('[aria-selected=true]'), b = e?.querySelector('.editor-head').getBoundingClientRect(); return e?.dataset.step === '{deep}' && b.top > 60 && b.bottom < innerHeight && document.querySelector('[data-way={way}]').ariaPressed === 'true' }})()")
    tab.run("document.querySelector('[data-way=source]').click()")
    expect("source: its lines are marked and in view", f"(() => {{ const all = [...document.querySelectorAll('.editor-source [data-selected]')]; return all.length > 1 && all[0].textContent.includes('Can two boards be joined?') && all[0].getBoundingClientRect().top > 60 && all[0].getBoundingClientRect().top < innerHeight }})()")
    tab.run("[...document.querySelectorAll('[data-line]')].find((e) => e.textContent.includes('List what has to be bought')).click()")
    expect("a click into the text chooses the step", "document.querySelector('editor-view').selected === 's2.1.2'")
    tab.run("(() => { const e = document.querySelector('.editor-filter'); e.value = 'walnut'; e.dispatchEvent(new Event('input')); })()")
    said = tab.run("document.querySelector('.editor-count').textContent")
    expect("the filter says how many of how many", "/^\\d+ of \\d+ steps \\(\\d+\\.\\d %\\)$/.test(document.querySelector('.editor-count').textContent)")
    for way in ("tree", "rows"):
        tab.run(f"document.querySelector('[data-way={way}]').click()")
        expect(f"{way}: the filter stays; what leads to a find is quiet, the rest is gone", f"(() => {{ const all = [...document.querySelectorAll('[role=treeitem]')], found = all.filter((e) => !('context' in e.dataset)); return document.querySelector('.editor-filter').value === 'walnut' && document.querySelector('.editor-count').textContent === {json.dumps(said)} && found.length === parseInt({json.dumps(said)}) && all.length > found.length && all.length < 20 }})()")
    tab.run("document.querySelector('.editor-bar > button').click()")
    tab.send("Input.insertText", text="label")
    tab.enter()
    expect("the jump leads to a step that the filter had hidden", "!document.querySelector('dialog').open && document.querySelector('.editor-filter').value === '' && document.querySelector('[aria-selected=true] strong').textContent === 'Write the label' && document.activeElement.ariaSelected === 'true'")
    tab.size(300, 560)
    expect("a long expression is whole and scrolls; only the folder may end in dots", "(() => { const body = document.querySelector('.editor-body'); const cut = [...document.querySelectorAll('.editor-rows *')].filter((e) => getComputedStyle(e).textOverflow === 'ellipsis'); return body.scrollWidth > 900 && cut.length === 1 && cut[0].title.endsWith('Order.flow') })()")
    tab.run("document.querySelector('.editor-body').scrollLeft = 700")
    expect("the name of the file and its button stay in view", "(() => { const b = document.querySelector('.editor-document button').getBoundingClientRect(); return b.left >= 0 && b.right <= innerWidth })()")
    panel("editor-panel.html?state=broken")
    expect("a broken program names the place", "document.querySelector('[role=alert]').textContent.includes('steps[0].from is a string')")
    panel("editor-report.html")
    expect("the report: headings, facts, packages, calls and states as words", "[...document.querySelectorAll('h1, h2')].length === 5 && document.querySelectorAll('tbody tr').length === 7 && ['file not found', 'already open further up', 'only known while it runs'].every((word) => document.querySelector('.editor-calls').textContent.includes(word))")
    report("view in VS Code", tab.take())

    # ---- the files: no colour of their own in the editor, and nothing is asked for elsewhere
    found = []
    for name in ("studio-panel", "editor-panel"):
        sheet = urllib.request.urlopen(f"{assets_address}/ui/{versions['ui']}/{name}.css").read().decode()
        rules = re.sub(r"/\*.*?\*/", "", sheet, flags=re.S)
        if re.search(r"@import|url\(|@font-face", rules):
            found.append(f"{name}.css asks for another file")
        if name == "editor-panel" and (own := re.findall(r"#[0-9a-f]{3,8}\b|(?<!, )rgba?\([^)]*\)", rules)):
            found.append(f"editor-panel.css has colours of its own: {own}")
        if name == "editor-panel" and (bare := re.findall(r"var\(--vscode-[\w-]+\)", rules)):
            found.append(f"editor-panel.css has no help where the editor names nothing: {bare}")
    for path in ("studio-panel.html", "editor-panel.html", *(f"{one}.html" for one in VIEWS)):
        panel(path)
        asked = tab.run("performance.getEntriesByType('resource').map((e) => e.name.split('/').at(-1))")
        if extra := [one for one in asked if re.search(r"ui\.css|theme|woff|all\.min|webawesome|kit", one)]:
            found.append(f"{path} loads {extra}")
    report("files of the panels", found + tab.take())
    tab.size(1440)
    print(count, "panels looked at", flush=True)


def filter_checks(tab):
    """The filter in the address, and the keyboard alone."""
    expect = expecting(tab)
    rows = "document.querySelectorAll('ui-filter-table tbody tr').length"
    for width in (390, 1440):
        tab.size(width)
        visit(tab, "index.html?filter=kind+%3D%3D+Schema#/filter-expression")
        expect("a link brings its filter", f"document.querySelector('#components input').value === 'kind == Schema' && {rows} > 0 && {rows} < 60")
        tab.run("document.querySelector('#components input').focus()")
        tab.key("Escape", 27)
        expect("Esc clears it, also in the address", f"document.querySelector('#components input').value === '' && {rows} === 60 && !location.search && document.activeElement.matches('#components input')")
        tab.send("Input.insertText", text="findings > 5")
        expect("typing filters at once and writes the address", f"{rows} > 0 && {rows} < 60 && new URL(location.href).searchParams.get('filter') === 'findings > 5'")
        for _ in range(2):
            tab.key("Tab", 9)
        expect("Tab leads to the button, then to the first example", "document.activeElement.matches('.ui-filter-example')")
        tab.enter()
        expect("Enter takes the example", "document.querySelector('#components input').value === 'kind == Library' && document.activeElement.matches('#components input')")
        expect("nothing scrolls sideways but the table", "document.documentElement.scrollWidth <= innerWidth")
        tab.run("location.hash = '#/dictionary'")
        expect("another page does not keep the filter", "document.documentElement.dataset.ready === 'dictionary' && !location.search", 8)
        tab.run("history.back()")
        expect("the way back brings it again", f"document.documentElement.dataset.ready === 'filter-expression' && document.querySelector('#components input')?.value === 'kind == Library' && {rows} < 60", 8)
    visit(tab, "index.html#/filter-expression")
    sums = tab.run("(async () => { const at = `${assets.address}/packages/filter/0.1.1-alpha.1/`; const bad = []; for (const line of (await (await fetch(at + 'SHA256SUMS')).text()).trim().split('\\n')) { const [sum, name] = line.split('  '); const hash = await crypto.subtle.digest('SHA-256', await (await fetch(at + name)).arrayBuffer()); if (sum !== [...new Uint8Array(hash)].map((one) => one.toString(16).padStart(2, '0')).join('')) bad.push(name); } return bad; })()")
    report("filter", tab.take() + [f"{name} is not the file that was noted" for name in sums])


def published_copy():
    """A copy of the website with the finished footers, as the workflow makes it; the server shows it below /published/."""
    if not Site.copy:
        folder = pathlib.Path(tempfile.mkdtemp(prefix="pages-"))
        atexit.register(shutil.rmtree, folder, ignore_errors=True)
        shutil.copytree(FOLDER.parent / "public", folder / "public", ignore=shutil.ignore_patterns("*.png"))
        Site.said = subprocess.run(["node", FOLDER.parent / "tools" / "footer.mjs", assets_folder or assets_address, folder / "public"], capture_output=True, text=True, encoding="utf-8")
        Site.copy = folder / "public"
    return Site.copy, Site.said


# Shared links whose pages are still to be written. Take each one out as soon as its page is there.
PAGES_TO_COME = {"https://www.cprima.net/contact", "https://www.cprima.net/privacy"}


def release_checks():
    """What has to be true before publishing and may be open in a preview."""
    (public, said), found = published_copy(), []
    if said.returncode:
        found.append(f"tools/footer.mjs: {said.stderr.strip()}")
    for file in sorted(public.rglob("*.html")):
        for words in re.findall(r"data-not-set>([^<]*)", file.read_text("utf-8")):
            found.append(f"{file.relative_to(public).as_posix()}: {words}")
    missing = re.search(r"open before a release: (.*)", said.stdout)
    open_points = missing[1].split(", ") if missing else []
    found += open_points
    if not options.release:
        print("open before a release:", ", ".join(open_points) or "nothing", flush=True)
        return
    shared = json.loads((assets_folder / "site/footer.json").read_text("utf-8")) if assets_folder else json.load(urllib.request.urlopen(f"{assets_address}/site/footer.json", timeout=30))
    for link in [shared["identity"] | {"href": shared["identity"]["url"]}] + [link for group in shared["groups"].values() for link in group["links"].values() if "href" in link]:
        address = link["href"]
        if address.startswith(PUBLISHED_SITE + "/"):  # published together with this state: the file has to be here
            if not (public / (address[len(PUBLISHED_SITE) + 1:] or "index.html")).is_file():
                found.append(f"shared link without a file: {address}")
            continue
        for attempt in range(3):
            status = answer(address)
            if status == 200:
                break
            time.sleep(5)
        else:
            if status == 404 and address in PAGES_TO_COME:
                print(f"known, this page does not exist yet: {address}", flush=True)
            else:
                found.append(f"shared link answers {status}: {address}")
    report("release", found)


EDGES = """(() => {
  const inner = (e) => { const box = e.getBoundingClientRect(), style = getComputedStyle(e); return [box.left + parseFloat(style.paddingLeft), box.right - parseFloat(style.paddingRight)]; };
  const parts = { header: document.querySelector('header[data-region=header]'), main: document.querySelector('[data-region=main]'), footer: document.querySelector('body > footer > site-footer') };
  const found = {}, wide = document.documentElement.clientWidth;
  for (const [name, part] of Object.entries(parts)) if (part) found[name] = inner(part);
  // What stands there has to reach these lines, too: the name at the left, the theme switcher at the right.
  if (parts.header) found.seen = [Math.min(...[...parts.header.children].filter((e) => e.getBoundingClientRect().width).map((e) => e.getBoundingClientRect().left)), Math.max(...[...parts.header.children].map((e) => e.getBoundingClientRect().right))];
  if (parts.footer) found.line = [parts.footer.querySelector('.ui-footer-line > *').getBoundingClientRect().left, found.footer[1]];
  return { ...found, wide, sideways: document.documentElement.scrollWidth - wide };
})()"""


def edge_checks(tab):
    """On a page, the content of header, main and footer begins and ends at the same two lines, whatever width is chosen."""
    for path, parts in (("patterns/webpage.html", 5), ("patterns/landing-product.html", 5), ("patterns/pricing.html", 5), ("patterns/newspaper.html", 5), ("patterns/minimal.html", 3)):
        for width in (390, 800, 1000, 1440, 1920):
            tab.size(width)
            visit(tab, path)
            for choice in ("narrow", "standard", "wide", "full"):
                tab.run(f"widths.choose('{choice}')")
                seen = tab.run(EDGES)
                wide, sideways = seen.pop("wide"), seen.pop("sideways")
                left, right = seen["main"]
                where = f"{path} at {width}, {choice}"
                if len(seen) != parts:
                    tab.problems.append(f"{where}: {len(seen)} parts to compare, not {parts}")
                tab.problems += [f"{where}: {name} from {a:.0f} to {b:.0f}, main from {left:.0f} to {right:.0f}" for name, (a, b) in seen.items() if abs(a - left) > 1 or abs(b - right) > 1]
                if abs(left - (wide - right)) > 1 or left < 15 or sideways > 0:
                    tab.problems.append(f"{where}: from {left:.0f} to {right:.0f} of {wide}, {sideways} too wide")
                if width == 1440:
                    print(f"  edges {path}, {choice}: {left:.0f} to {right:.0f}", flush=True)
            tab.run("widths.reset()")
    # A page with a sidebar: the footer spans sidebar and content, and takes the edges of the header.
    for width in (390, 1440, 1920):
        tab.size(width)
        visit(tab, "index.html")
        seen = tab.run(EDGES)
        if max(abs(a - b) for a, b in zip(seen["header"], seen["footer"])) > 1:
            tab.problems.append(f"index.html at {width}: header {seen['header']}, footer {seen['footer']}")
    tab.size(1440)
    report("edges", tab.take())


def box_checks(tab):
    """Tick boxes and what belongs to them stand in one vertical line."""
    for width in (390, 1440):
        tab.size(width)
        for page, line, edge in (("checklist", "#check-do .ui-todo input", "left"), ("checklist", "#check-do .ui-todo input", "right"), ("filter-checkboxes", "#filter-orders label small", "right"), ("filter-checkboxes", "#filter-orders input", "left")):
            tab.open(page, True)
            tab.run("settled()")
            at = tab.run(f"[...document.querySelectorAll('{line}')].map((e) => e.getBoundingClientRect().{edge})")
            if len(at) < 3 or max(at) - min(at) > 1:
                tab.problems.append(f"{page} at {width}: {line}, {edge} edges {[round(x) for x in at]}")
        tab.open("checklist", True)
        tab.run("settled()")
        both = tab.run("[...document.querySelectorAll('#check-do .ui-todo input, #check-answer .ui-answers dd')].map((e) => [e.closest('.ui-check-card').getBoundingClientRect().right - e.getBoundingClientRect().right, e.localName])")
        if max(x for x, _ in both) - min(x for x, _ in both) > 1:
            tab.problems.append(f"checklist at {width}: boxes and answers end at different places: {both}")
    tab.size(1440)
    report("boxes", tab.take())


def alike(mine, other):
    """The same words and address; the same place, give or take one pixel."""
    a, b = mine.split(" | "), other.split(" | ")
    if len(a) == 5:
        near = all(abs(int(x) - int(y)) <= 1 for x, y in zip(a[3].split(), b[3].split()))
        return near and a[:3] + a[4:] == b[:3] + b[4:]
    return a == b


def newspaper_checks(tab):
    """Front page, sections and every article in every theme and width: readable, whole columns, one dominant story."""
    expect = expecting(tab)
    folder = FOLDER.parent / "public/fixtures/articles"
    issue = json.loads((folder / "issue.json").read_text("utf-8"))
    routes = [""] + [f"section/{section['id']}" for section in issue["sections"]] + [f"article/{name}" for section in issue["sections"] for name in section["pages"]]
    for theme in THEMES:
        for route in routes:
            for width in (1440, 820, 390):
                tab.size(width)
                visit(tab, f"patterns/newspaper.html#/{route}")
                tab.run(f"themes.choose('{theme}')")
                expect(f"newspaper {route}: ready", "document.querySelector('main').dataset.state === 'ready' && ![...document.querySelectorAll('ui-bars, ui-scores')].some((e) => e.dataset.state !== 'drawn')", 10)
                tab.run("settled()")
                found = tab.run("layoutProblems()") + tab.run("widthProblems()") + tab.run("newspaperProblems()")
                report(f"newspaper {route or 'front'} at {width}, {theme}", found + tab.take())
    tab.size(1440)
    visit(tab, "patterns/newspaper.html")
    expect("one dominant story", "(() => { const size = (e) => parseFloat(getComputedStyle(e).fontSize); const [first, ...others] = document.querySelectorAll('.ui-front .ui-headline'); return others.length >= 4 && others.every((e) => size(e) < .65 * size(first)) && document.querySelectorAll('.ui-front .ui-news-picture').length === 1 })()")
    expect("the side column stands beside the lead story", "document.querySelector('.ui-side').getBoundingClientRect().left > document.querySelector('.ui-story-lead').getBoundingClientRect().right")
    expect("every jump line leads to the page it names", "[...document.querySelectorAll('.ui-jump a')].length >= 5")
    tab.run("document.querySelector('.ui-story-lead .ui-jump a').click()")
    expect("the lead story opens on the page named", "location.hash === '#/article/lead' && document.querySelector('.ui-folio').textContent.includes('Page 2') && document.activeElement.localName === 'h1'")
    for name, most in (("narrow", 672 + 80), ("wide", 1440)):
        tab.run(f"widths.choose('{name}')")
        expect(f"the width {name} holds", f"document.querySelector('.ui-news').getBoundingClientRect().width <= {most} && newspaperProblems().length === 0")
    tab.run("widths.reset()")
    tab.run("location.hash = '#/article/nothing'")
    expect("an unknown article gives a message", "document.querySelector('[role=alert]')?.textContent.includes('404')")
    tab.take()  # the answer 404 was wanted
    visit(tab, "patterns/newspaper.html#/article/long-read")
    tab.send("Emulation.setEmulatedMedia", media="print")
    expect("printed: three columns, no header, no navigation", "getComputedStyle(document.querySelector('.ui-columns')).columnCount === '3' && !document.querySelector('header[data-region=header]').checkVisibility() && !document.querySelector('.ui-news-more').checkVisibility()")
    tab.send("Emulation.setEmulatedMedia", media="")
    expect("the page asks search engines to leave it out", "document.querySelector('meta[name=robots]').content === 'noindex'")
    report("newspaper", tab.take())
    print(len(routes), "pages of the newspaper", flush=True)


def typeface_checks(tab):
    """Without the component library, and without the font files, a page still does not fall back to the browser's own typeface."""
    expect = expecting(tab)
    family = "getComputedStyle(document.{}).fontFamily"
    tab.send("Network.enable")
    tab.send("Network.setBlockedURLs", urls=["*webawesome.css*", "*native.css*", "*themes/default.css*"])
    visit(tab, "patterns/webpage.html")
    expect("the typefaces do not depend on the library", f"{family.format('body')}.startsWith('\"Linux Libertine\"') && {family.format('querySelector(\"h1\")')}.startsWith('\"Linux Biolinum\"') && [...document.fonts].some((e) => e.family.includes('Libertine') && e.status === 'loaded')")
    tab.problems = [problem for problem in tab.problems if problem.startswith("expected")]  # the blocked files
    tab.send("Network.setBlockedURLs", urls=["*.woff2"])
    visit(tab, "patterns/webpage.html")
    expect("behind them stand serif and sans typefaces of the device, before the browser's own", f"/Charter, Georgia, Cambria/.test({family.format('body')}) && /system-ui/.test({family.format('querySelector(\"h1\")')})")
    tab.problems = [problem for problem in tab.problems if problem.startswith("expected")]  # the blocked files
    tab.send("Network.setBlockedURLs", urls=[])
    tab.send("Network.disable")
    report("typefaces", tab.take())


def width_checks(tab):
    """The chosen width is what the page shows, on every layout that offers it; it stays, and nothing scrolls sideways."""
    expect = expecting(tab)
    main = "document.querySelector('[data-region=main]')"
    for path in ("index.html#/colours", "patterns/webpage.html", "patterns/landing-product.html", "patterns/pricing.html"):
        for width in (390, 1280, 1920, 2560):
            tab.size(width)
            visit(tab, path)
            for name in ("narrow", "wide", "full", "standard"):
                tab.run(f"widths.choose('{name}')")
                expect(f"{path} at {width}: {name}", f"""(() => {{
                  const root = document.documentElement, style = getComputedStyle({main}), pad = parseFloat(style.paddingLeft) + parseFloat(style.paddingRight), box = {{ width: {main}.getBoundingClientRect().width - pad }};
                  const inner = {main}.parentElement.clientWidth - [...document.querySelectorAll('[data-region=sidebar], [data-region=aside]')].reduce((sum, e) => sum + e.getBoundingClientRect().width, 0);
                  const token = getComputedStyle(root).getPropertyValue('--ui-width-{name}').trim();
                                    const wanted = token === '100%' ? inner - pad : Math.min(inner - pad, parseFloat(token) * 16);
                  const text = [...{main}.querySelectorAll('p')].filter((e) => e.checkVisibility());
                  return root.scrollWidth <= innerWidth && Math.abs(box.width - wanted) < 2 && text.every((e) => e.getBoundingClientRect().width <= 44 * 16 + 1);
                }})()""")
                expect(f"{path} at {width}: the switcher shows when it changes something", f"(document.querySelector('.ui-actions width-switcher').getBoundingClientRect().width > 0) === {str(width > 899).lower()}")
    tab.size(1920)
    visit(tab, "patterns/webpage.html")
    tab.run("widths.choose('wide')")
    visit(tab, "patterns/pricing.html")
    expect("the next page has the same width", "document.documentElement.dataset.width === 'wide' && document.querySelector('width-switcher select').value === 'wide'")
    tab.run("(() => { const e = document.querySelector('width-switcher select'); e.focus(); e.value = 'narrow'; e.dispatchEvent(new Event('change', { bubbles: true })); })()")
    expect("the switcher changes it, and has a label", "document.documentElement.dataset.width === 'narrow' && document.querySelector('width-switcher select').labels[0].textContent.startsWith('Width of the page')")
    tab.run("widths.reset()")
    report("width", tab.take())


def slide_checks(tab):
    """Every slide in every theme and size fits its frame and can be read; moving, reloading, overview and printing work."""
    expect = expecting(tab)
    at = "deck.getCurrentSlide().id"
    path = "patterns/presentation.html"
    for width, height in ((1440, 900), (820, 1100), (390, 800)):
        tab.size(width, height)
        visit(tab, path)
        expect("the deck is ready", "document.documentElement.dataset.ready === 'slides'", 15)
        tab.run("deck.configure({ transition: 'none' })")  # measured at rest, not while moving
        count = tab.run("deck.getTotalSlides()")
        for theme in THEMES:
            tab.run(f"themes.choose('{theme}')")
            for number in range(count):
                found = tab.run(f"deck.slide({number}, 0, 99); settled().then(() => slideProblems())")
                report(f"slide {number + 1} at {width}, {theme}", found + tab.take())
    tab.run("themes.choose('solarized-light')")
    tab.size(1440)
    visit(tab, path)
    expect("the first slide", f"{at} === 'title'", 15)
    tab.key("ArrowRight", 39)
    expect("the arrow key leads on, and the address follows", f"{at} === 'thought' && location.hash === '#/thought'")
    tab.key("ArrowRight", 39)
    tab.key("ArrowRight", 39)
    expect("steps appear one by one", f"{at} === 'steps' && document.querySelectorAll('#steps .fragment.visible').length === 1")
    tab.run("location.hash = '#/table'")
    expect("an address leads to its slide", f"{at} === 'table'")
    tab.send("Page.reload")
    time.sleep(.5)
    expect("it survives a reload", f"window.deck && {at} === 'table'", 15)
    tab.key("Escape", 27)
    expect("the overview shows the slides around this one", "deck.isOverview() && [...document.querySelectorAll('.slides > section')].filter((e) => getComputedStyle(e).display !== 'none' && getComputedStyle(e).visibility !== 'hidden').length >= 8")
    tab.key("Escape", 27)
    expect("speaker notes are there, and hidden from the audience", "deck.getSlideNotes(document.getElementById('title')).includes('Press S') && getComputedStyle(document.querySelector('aside.notes')).display === 'none'")
    tab.send("Emulation.setEmulatedMedia", features=[{"name": "prefers-reduced-motion", "value": "reduce"}])
    visit(tab, path)
    expect("less movement is respected", "window.deck && deck.getConfig().transition === 'none' && deck.getConfig().autoAnimate === false", 15)
    tab.send("Emulation.setEmulatedMedia", features=[])
    visit(tab, path + "?print-pdf")
    expect("all slides are laid out for printing", "window.deck && document.querySelectorAll('.pdf-page').length === deck.getTotalSlides()", 15)
    printed = base64.b64decode(tab.send("Page.printToPDF", preferCSSPageSize=True, printBackground=True)["data"])
    pages = len(re.findall(rb"/Type\s*/Page\b", printed))
    if pages != count:
        tab.problems.append(f"the PDF has {pages} pages instead of {count}")
    report("slides", tab.take())
    print(count, "slides", flush=True)


LOOKS = FOLDER / "pictures"
BLOCK, UNLIKE, OTHER = 8, 10, 0.002
COMPARE = """(async ([first, second, block, unlike]) => {
  const read = async (data) => {
    const picture = new Image(); picture.src = 'data:image/png;base64,' + data; await picture.decode();
    const sheet = new OffscreenCanvas(picture.width, picture.height), pen = sheet.getContext('2d', { willReadFrequently: true });
    pen.drawImage(picture, 0, 0); return pen.getImageData(0, 0, picture.width, picture.height);
  };
  const [a, b] = [await read(first), await read(second)];
  if (a.width !== b.width || a.height !== b.height) return { size: [a.width, a.height, b.width, b.height] };
  const wide = Math.ceil(a.width / block), sums = new Float64Array(wide * Math.ceil(a.height / block));
  for (let at = 0; at < a.data.length; at += 4) {
    const pixel = at / 4, where = Math.floor(Math.floor(pixel / a.width) / block) * wide + Math.floor(pixel % a.width / block);
    sums[where] += (Math.abs(a.data[at] - b.data[at]) + Math.abs(a.data[at + 1] - b.data[at + 1]) + Math.abs(a.data[at + 2] - b.data[at + 2])) / 3 / block / block;
  }
  const other = [...sums.keys()].filter((at) => sums[at] > unlike);
  const rows = other.map((at) => Math.floor(at / wide)), columns = other.map((at) => at % wide);
  return { share: other.length / sums.length, from: [Math.min(...columns) * block, Math.min(...rows) * block], to: [Math.max(...columns) * block + block, Math.max(...rows) * block + block] };
})"""


EMPTY_WORDS = {"here", "click here", "click", "more", "learn more", "read more", "see more", "details", "link", "go", "start", "continue", "next", "submit", "ok", "this", "page", "try it", "get started", "discover", "explore", "find out more"}


def landing_checks(tab):
    """The family of landing pages: one main action, links that say where they lead, and claims with a source."""
    listed = json.load(urllib.request.urlopen(f"{assets_address}/ui/{versions['ui']}/layouts.json"))["layouts"]
    family = [layout["id"] for layout in listed if layout["id"].startswith("landing-")]
    if len(family) != 8:
        report("landing pages", [f"{len(family)} of them, and not eight"])
    for name in family:
        tab.size(1440)
        visit(tab, f"patterns/{name}.html")
        seen = tab.run("""(() => {
          const name = (e) => (e.ariaLabel || e.textContent || e.querySelector('img')?.alt || '').trim().replace(/\\s+/g, ' ');
          const main = [...document.querySelectorAll('main wa-button[variant=brand]')];
          return { actions: [...new Set(main.map((e) => name(e) + ' -> ' + e.getAttribute('href')))], first: main[0]?.getBoundingClientRect().bottom, links: [...document.querySelectorAll('main a[href], main wa-button[href]')].map((e) => [name(e), e.getAttribute('href')]),
            jumps: [...document.querySelectorAll('main [href^="#"]')].filter((e) => !document.getElementById(e.getAttribute('href').slice(1))).map(name), h1: document.querySelectorAll('h1').length, lead: document.querySelector('.ui-hero p')?.textContent.length ?? 0,
            claims: [...document.querySelectorAll('.ui-evidence > div')].filter((e) => !e.querySelector('a[href]')).map((e) => e.textContent) };
        })()""")
        found = []
        if len(seen["actions"]) != 1:
            found.append(f"{len(seen['actions'])} main actions: {seen['actions']}")
        if not seen["first"] or seen["first"] > 900:
            found.append("the main action is not on the first screen")
        if seen["h1"] != 1 or seen["lead"] < 40:
            found.append("it does not say at once what it is and for whom")
        found += [f"the link {words!r} does not say where it leads ({to})" for words, to in seen["links"] if not words or words.lower().strip(" .!→") in EMPTY_WORDS]
        found += [f"the link {words!r} leads to nothing on this page" for words in seen["jumps"]] + [f"a claim without a source: {claim}" for claim in seen["claims"]]
        for _, to in seen["links"]:
            if not to.startswith(("#", "http")):
                address = urllib.parse.urljoin(f"{ADDRESS}patterns/{name}.html", to)
                if answer(address.split("#")[0]) != 200:
                    found.append(f"{to} is not there")
                elif "index.html#/" in to and to.split("#/")[1] not in tab.run("import(new URL('../site.js', location.href)).then((site) => site.pages.map((page) => page.id))"):
                    found.append(f"{to}: there is no such page")
        report(name, found + tab.take())

    # ---- the block with files: tabs, and everything without scripts
    visit(tab, "patterns/landing-resource.html")
    expect = expecting(tab)
    expect("one part is shown, and its tab is chosen", "document.querySelectorAll('ui-parts [role=tab]').length === 3 && [...document.querySelectorAll('ui-parts [role=tabpanel]')].filter((e) => e.checkVisibility()).length === 1")
    tab.run("document.querySelector('ui-parts [role=tab]').focus()")
    tab.key("ArrowRight", 39)
    expect("the arrow chooses the next one", "document.activeElement.textContent === 'Things' && document.activeElement.ariaSelected === 'true' && document.querySelector('ui-parts [role=tabpanel]:not([data-away]) img').checkVisibility()")
    tab.key("End", 35)
    expect("End leads to the last", "document.activeElement.textContent === 'Expected result'")
    wrong = tab.run("""(async () => {
      const found = [];
      for (const row of document.querySelectorAll('.ui-files li')) {
        const link = row.querySelector('a'), data = await (await fetch(link.href)).arrayBuffer();
        const sum = [...new Uint8Array(await crypto.subtle.digest('SHA-256', data))].map((e) => e.toString(16).padStart(2, '0')).join('');
        if (row.querySelector('code').textContent !== sum) found.push(link.href + ': another SHA-256');
        if (!row.textContent.includes(data.byteLength.toLocaleString('en') + ' bytes') && !row.textContent.includes((data.byteLength / 1024).toFixed(1) + ' KB')) found.push(link.href + ': another size');
      }
      const { checked } = await import('ui');
      try { checked('solution', await (await fetch('../fixtures/downloads/solution.json')).json()); } catch (error) { found.push(error.message); }
      return found;
    })()""")
    tab.problems += wrong
    tab.send("Emulation.setScriptExecutionDisabled", value=True)
    tab.send("Page.navigate", url=f"{ADDRESS}patterns/landing-resource.html")
    time.sleep(1.5)
    tab.send("Emulation.setScriptExecutionDisabled", value=False)
    expect("without scripts every part is there, with its heading", "document.querySelectorAll('ui-parts > section').length === 3 && [...document.querySelectorAll('ui-parts > section > :is(h3, h4)')].every((e) => e.checkVisibility() && e.getBoundingClientRect().height > 10) && document.querySelectorAll('.ui-files a[download]').length === 2")
    report("files to download", tab.take())


FRAMES = ("landing-product", "landing-project", "landing-event", "ci-cd")

# What is read in the frames, without what is repeated because it goes on on another slide.
FRAME_TEXT = """(() => {
  const copy = document.querySelector('ui-frames').cloneNode(true);
  for (const e of copy.querySelectorAll('ui-prices[data-again]')) { e.removeAttribute('data-again'); for (const one of e.querySelectorAll('.ui-period, .ui-price-note')) one.remove(); }
  for (const e of copy.querySelectorAll('[data-again], .ui-frame-part, .ui-forms, .ui-slide-bar, .controls, .progress, .slide-number, .aria-status, .speaker-notes, .backgrounds, .pause-overlay, aside')) e.remove();
  return copy.textContent.replace(/\\s+/g, '');
})()"""


def frames_checks(tab):
    """One content in two forms: as a page and as slides of 16:9, with the same texts."""
    expect = expecting(tab)
    ready = "!!window.deck && document.querySelector('ui-frames').dataset.ready === 'slides'"
    fetch_deck = "window.deck = document.querySelector('ui-frames').deck"
    for name in FRAMES:
        path = f"patterns/{name}.html"
        tab.size(1440)
        visit(tab, path)
        texts = {"page": tab.run(FRAME_TEXT)}
        expect(f"{name}: a frame is 16:9, or higher when it needs to be", "[...document.querySelectorAll('ui-frames > .ui-frame')].every((e) => { const r = e.getBoundingClientRect(); return r.width / r.height < 1.79 && e.scrollHeight <= e.clientHeight + 1; })")
        for width, height in ((1280, 762), (1920, 1122), (1024, 768), (844, 390)):
            tab.size(width, height)
            visit(tab, path + "?form=slides")
            expect(f"{name}: the slides are ready at {width}", f"({fetch_deck}, {ready})", 15)
            tab.run("deck.configure({ transition: 'none' })")
            texts[width] = tab.run(FRAME_TEXT)
            for theme in THEMES if width == 1280 else THEMES[:1]:
                tab.run(f"themes.choose('{theme}')")
                for number in range(tab.run("deck.getTotalSlides()")):
                    found = tab.run(f"deck.slide({number}); settled().then(() => slideProblems())")
                    if width < 1280:
                        found = [problem for problem in found if "pixels high" not in problem]
                    found += tab.run("""(() => {
                      const slide = deck.getCurrentSlide(), small = new Set();
                      const walk = document.createTreeWalker(slide, NodeFilter.SHOW_TEXT);
                      while (walk.nextNode()) {
                        const e = walk.currentNode.parentElement;
                        if (walk.currentNode.textContent.trim() && !e.closest('aside, script, [role=status]') && e.checkVisibility() && parseFloat(getComputedStyle(e).fontSize) < 18) small.add(`${e.localName} "${walk.currentNode.textContent.trim().slice(0, 30)}" has ${getComputedStyle(e).fontSize}`);
                      }
                      return [...small];
                    })()""")
                    report(f"{name}, slide {number + 1} at {width}, {theme}", found + tab.take())
            tab.run("themes.choose('solarized-light')")
        different = [form for form, text in texts.items() if text != texts["page"]]
        if different:
            report(name, [f"the texts of the slides differ from the page: {different}"])
        tab.size(390, 844)
        visit(tab, path + "?form=slides")
        expect(f"{name}: a phone held upright gets the page, and is told why", "!document.querySelector('.reveal') && document.querySelector('.ui-forms [role=status]').textContent.includes('sideways')")
        report(f"{name} at 390", tab.run("widthProblems()"))

    # ---- moving between the forms, with the keyboard and the back button
    tab.size(1440)
    visit(tab, "patterns/landing-product.html")
    tab.run("document.querySelector('#prices').scrollIntoView(); document.querySelectorAll('.ui-forms a')[1].focus({ preventScroll: true })")
    tab.enter()
    expect("the switch leads to the slide of the frame that was seen", f"({fetch_deck}, {ready}) && deck.getCurrentSlide().id === 'prices' && location.search === '?form=slides'", 15)
    tab.key("ArrowRight", 39)
    expect("the arrow key leads on", "deck.getCurrentSlide().id === 'asked'")
    tab.key("ArrowLeft", 37)
    expect("and back", "deck.getCurrentSlide().id === 'prices'")
    expect("a jump on the page is a jump between slides", "(document.querySelector('#start a[href=\"#what\"]').click(), true)")
    expect("the slide is there", "deck.getCurrentSlide().id === 'what'")
    expect("only the speaker sees the notes", "deck.getSlideNotes(document.getElementById('start')).includes('Ask first') && !document.querySelector('#start aside').checkVisibility()")
    tab.run("document.querySelector('.ui-forms a').focus()")
    tab.enter()
    expect("back to the page, at the same frame", "document.readyState === 'complete' && !document.querySelector('.reveal') && location.search === '' && location.hash === '#what'", 15)
    for _ in range(8):
        if tab.run("location.search === '?form=slides'"):
            break
        tab.run("history.back()")
        time.sleep(.7)
    expect("the back button leads to the slides again", f"location.search === '?form=slides' && ({fetch_deck}, {ready})", 15)
    visit(tab, "patterns/landing-event.html#sign-up")
    tab.run("document.querySelector('#list [name=name]').focus()")
    tab.send("Input.insertText", text="Somebody")
    tab.enter()
    expect("the form says that nothing was sent", "document.querySelector('#list [role=status]').textContent.startsWith('Nothing was sent') && location.search === ''")

    # ---- on paper: one frame on each sheet, from both forms
    for form, address in (("page", "patterns/landing-product.html"), ("slides", "patterns/landing-product.html?form=slides&print-pdf")):
        visit(tab, address)
        if form == "slides":
            expect("the slides are laid out for printing", "document.querySelectorAll('.pdf-page').length === 7", 15)
        printed = base64.b64decode(tab.send("Page.printToPDF", preferCSSPageSize=True, printBackground=True)["data"])
        words = [len(page.extract_text().split()) for page in pypdf.PdfReader(io.BytesIO(printed)).pages]
        if len(words) != 7 or min(words) < 8:
            report("print", [f"from the {form}: {len(words)} sheets and not 7, with {words} words"])
    report("frames", tab.take())


def slide_picture_checks(tab):
    """Prices, comparisons and pictures as slides inside their own page, and the two picture slides of the deck."""
    expect = expecting(tab)
    ready = "document.querySelector('ui-frames')?.dataset.ready === 'slides' && !!(window.deck = document.querySelector('ui-frames').deck)"
    for page, slides in (("price-tiers", 3), ("feature-comparison", 2), ("comparison", 1), ("picture-with-marks", 3)):
        tab.size(1440)
        visit(tab, f"index.html#/{page}")
        expect(f"{page}: the page is there", "!!document.querySelector('ui-frames .ui-forms') && [...document.querySelectorAll('ui-marked-picture')].every((e) => e.dataset.state)", 15)
        text = tab.run(FRAME_TEXT)
        visit(tab, f"index.html?form=slides#/{page}")
        expect(f"{page}: {slides} slides", f"{ready} && deck.getTotalSlides() === {slides}", 15)
        if tab.run(FRAME_TEXT) != text:
            report(page, ["the texts of the slides differ from the page"])
        for theme in THEMES:
            tab.run(f"themes.choose('{theme}')")
            for number in range(slides):
                found = tab.run(f"""(async () => {{
                  deck.slide({number}); await settled();
                  const slide = deck.getCurrentSlide(), frame = slide.getBoundingClientRect(), found = [];
                  for (const e of slide.querySelectorAll('*')) {{ const r = e.getBoundingClientRect(); if (r.width && e.checkVisibility() && !e.closest('svg, wa-comparison') && (r.bottom > frame.bottom + 1 || r.right > frame.right + 1)) found.push(`cut off: ${{e.localName}}.${{e.className}}`); }}
                  for (const e of slide.querySelectorAll('td, th, p, li, h3, h4, label, .ui-two-name')) if (e.checkVisibility() && parseFloat(getComputedStyle(e).fontSize) < 18) found.push(`${{e.localName}} has ${{getComputedStyle(e).fontSize}}`);
                  return found.slice(0, 4);
                }})()""")
                report(f"{page}, slide {number + 1}, {theme}", found + tab.run("contrastProblems()") + tab.take())
        tab.run("themes.choose('solarized-light')")
    visit(tab, "index.html?form=slides#/feature-comparison")
    expect("the head is repeated, and no row is lost", f"{ready} && [...document.querySelectorAll('.slides table')].map((e) => e.tHead.rows.length + '+' + e.tBodies[0].rows.length).join() === '1+7,1+6' && document.querySelectorAll('.ui-frame-part')[1].textContent.trim() === '2 of 2'", 15)
    visit(tab, "index.html?form=slides#/price-tiers")
    expect("six tiers go on two slides, and the suggested one is marked in words", f"{ready} && [...document.querySelectorAll('.slides .ui-tiers')].map((e) => e.children.length).join() === '3,3,3' && document.querySelectorAll('.ui-tier-mark').length === 2", 15)
    expect("both slides show the same period", "(document.querySelector('#tiers-six [value=year]').click(), [...document.querySelectorAll('#tiers-six, #tiers-six-2')].every((e) => e.querySelector('ui-prices').period === 'year' && e.textContent.includes('per year')))")

    # ---- marks: where the metadata says, in every size
    places = """(async () => {
      const found = [];
      for (const one of document.querySelectorAll('ui-marked-picture[data-state=drawn]')) {
        if (!one.checkVisibility()) continue;
        const { readArtifact } = await import('ui'), schema = await (await fetch(one.getAttribute('schema'))).json();
        const { metadata } = await readArtifact(await (await fetch(one.getAttribute('src'))).blob(), { schemas: { [schema.properties.schemaVersion.const]: schema } });
        const picture = one.querySelector('img').getBoundingClientRect(), scale = picture.width / metadata.image.width;
        const wanted = metadata.details.annotations.filter((mark) => mark.kind !== 'dim'), drawn = [...one.querySelectorAll('[data-layer=drawing] .ui-mark')];
        if (drawn.length !== wanted.length) found.push(`${drawn.length} marks, and ${wanted.length} in the metadata`);
        wanted.forEach(({ box }, at) => {
          const r = drawn[at].getBoundingClientRect();
          const off = Math.max(Math.abs(r.x - picture.x - box.x * scale), Math.abs(r.y - picture.y - box.y * scale), Math.abs(r.width - box.width * scale), Math.abs(r.height - box.height * scale));
          if (off > 1.5 || !r.width) found.push(`mark ${at + 1} is ${off.toFixed(1)} pixels from its place`);
        });
        const words = one.querySelector('.ui-marked-words').getBoundingClientRect();
        if (words.left < picture.right && words.top < picture.bottom) found.push('the words cover the picture');
      }
      return found;
    })()"""
    for width, height in ((1280, 762), (1920, 1122), (1024, 768)):
        tab.size(width, height)
        visit(tab, "patterns/presentation.html#/marks")
        expect("the slide with marks", "window.deck?.getCurrentSlide()?.id === 'marks' && document.querySelector('.present ui-marked-picture')?.dataset.state === 'drawn'", 15)
        report(f"marks at {width}", tab.run(places))
        visit(tab, "index.html#/picture-with-marks")
        expect("the page with marks", "document.querySelectorAll('ui-marked-picture[data-state]').length === 3", 15)
        report(f"marks on the page at {width}", tab.run(places))
    expect("a picture without marks says so", "document.querySelector('#marks-none').textContent.includes('carries no marks') && document.querySelector('#marks-none img').checkVisibility()")
    tab.run("""(() => { const one = document.createElement('ui-marked-picture'); one.id = 'newer'; one.setAttribute('src', 'fixtures/screenshots/table-1.1.0.png');
      const real = window.fetch; window.fetch = async (at, ...more) => {
        const answer = await real(at, ...more); if (!String(at).endsWith('table-1.1.0.png')) return answer;
        const bytes = new Uint8Array(await answer.arrayBuffer()), text = new TextDecoder('latin1').decode(bytes), from = text.indexOf('0.1.1-draft');
        bytes.set(new TextEncoder().encode('9.1.1-draft'), from); return new Response(bytes); };
      document.querySelector('main').append(one); })()""")
    expect("a picture that is changed or newer is shown plainly, with the reason", "document.querySelector('#newer')?.dataset.state === 'plain' && document.querySelector('#newer').textContent.includes('without marks') && !!document.querySelector('#newer img')")
    tab.take()

    # ---- step by step, and the keys of the border; for a browser that is allowed to move
    tab.size(1280, 762)
    tab.send("Emulation.setEmulatedMedia", features=[{"name": "prefers-reduced-motion", "value": "no-preference"}])
    visit(tab, "patterns/presentation.html#/marks")
    marks = "[...document.querySelectorAll('.present .ui-marked-words li')].filter((e) => e.checkVisibility({ visibilityProperty: true })).length + [...document.querySelectorAll('.present [data-layer] > [data-kind]')].filter((e) => e.checkVisibility({ visibilityProperty: true })).length"
    expect("first the picture alone", f"window.deck?.getCurrentSlide()?.id === 'marks' && {marks} === 0", 15)
    for seen in (2, 4):
        tab.key("ArrowRight", 39)
        expect("one mark and its words more", f"{marks} === {seen}")
    tab.key("ArrowLeft", 37)
    expect("back takes one away", f"{marks} === 2 && deck.getCurrentSlide().id === 'marks'")
    visit(tab, "patterns/presentation.html#/two-pictures")
    border = "document.querySelector('.present wa-comparison')"
    expect("first the first picture", f"window.deck?.getCurrentSlide()?.id === 'two-pictures' && {border}.position === 100", 15)
    # What is seen is measured, not what the component calls it: the evening is light in the middle of the sky, the night is dark.
    def brightness(share):
        x, y = tab.run(f"(() => {{ const r = {border}.getBoundingClientRect(); return [r.x + r.width * {share}, r.y + r.height * .3]; }})()")
        time.sleep(.5)
        shot = base64.b64encode(base64.b64decode(tab.send("Page.captureScreenshot", format="png", clip={"x": x, "y": y, "width": 6, "height": 6, "scale": 1})["data"])).decode()
        return tab.run(f"""(async () => {{ const p = await createImageBitmap(await (await fetch('data:image/png;base64,{shot}')).blob()), c = new OffscreenCanvas(6, 6).getContext('2d'); c.drawImage(p, 0, 0); const d = c.getImageData(3, 3, 1, 1).data; return d[0] + d[1] + d[2]; }})()""")

    def seen(step, left, right):
        found = ["evening" if brightness(share) > 330 else "night" for share in (.1, .9)]
        if found != [left, right]:
            report("two pictures", [f"{step}: {found[0]} on the left and {found[1]} on the right, not {left} and {right}"])
    names = "[...document.querySelectorAll('.present .ui-two-name')].filter((e) => e.checkVisibility()).map((e) => e.textContent).join()"
    seen("first step", "evening", "evening")
    expect("only its name", f"{names} === 'In the evening'")
    tab.key("ArrowRight", 39)
    expect("then both", f"{border}.position === 50 && {names} === 'In the evening,At night'")
    seen("second step", "evening", "night")
    tab.run(f"{border}.shadowRoot.querySelector('[tabindex=\"0\"], [role=scrollbar], [role=slider]').focus()")
    tab.key("ArrowRight", 39)
    expect("the arrow key moves the border and not the slide", f"{border}.position !== 50 && deck.getCurrentSlide().id === 'two-pictures' && document.querySelectorAll('.present .fragment.visible').length === 1")
    tab.run("document.activeElement.blur()")
    tab.key("ArrowRight", 39)
    expect("without the focus the key belongs to the slides again", f"{border}.position === 0 && {names} === 'At night'")
    seen("last step", "night", "night")
    tab.send("Emulation.setEmulatedMedia", features=[])

    # ---- on paper
    visit(tab, "patterns/presentation.html?print-pdf")
    expect("on paper the pictures stand side by side, and every mark has its number", "document.querySelectorAll('.pdf-page').length === 15 && document.querySelector('#marks ui-marked-picture')?.dataset.state === 'drawn'", 15)
    tab.send("Emulation.setEmulatedMedia", media="print")
    expect("side by side", "[...document.querySelectorAll('#two-pictures .ui-side-by-side img')].filter((e) => e.getBoundingClientRect().width > 300).length === 2 && !document.querySelector('#two-pictures .ui-two-stage').checkVisibility()")
    expect("all marks", "document.querySelectorAll('#marks [data-away]').length === 0 && document.querySelectorAll('#marks .ui-marked-words li').length === 2 && document.querySelectorAll('#marks .ui-mark-number').length === 1")
    tab.send("Emulation.setEmulatedMedia", media="")
    report("picture slides", tab.take())


def diagram_checks(tab):
    """Processes and decisions from files: everything is drawn, in its place, and a bad file is refused in words."""
    expect = expecting(tab)
    made = FOLDER.parent / "public" / "fixtures" / "diagrams"
    large, decisions = (made / "lending-everything.bpmn").read_text("utf-8"), (made / "price-everything.dmn").read_text("utf-8")
    drawn = "document.querySelectorAll('{0}[data-state=drawn]').length === {1}"

    # ---- everything in the file is in the picture, where the file says; the file is counted here and not by the viewer
    places = """(async () => {
      const found = [];
      for (const one of document.querySelectorAll('ui-process-diagram[src], ui-decision[src]:not([decision])')) {
        if (!one.checkVisibility()) continue;
        const name = one.getAttribute('src').split('/').at(-1), xml = new DOMParser().parseFromString(await (await fetch(one.getAttribute('src'))).text(), 'application/xml');
        const all = (local, root = xml) => [...root.getElementsByTagNameNS('*', local)];
        const process = one.localName === 'ui-process-diagram', kind = process ? 'BPMN' : 'DMN';
        const plane = all(kind + 'Diagram')[0], shapes = all(kind + 'Shape', plane), edges = all(kind + 'Edge', plane);
        const parts = [...one.querySelectorAll('.ui-part')], lines = [...one.querySelectorAll('.ui-line-group')];
        if (!shapes.length || parts.length !== shapes.length || lines.length !== edges.length) found.push(`${name}: ${parts.length} parts and ${lines.length} lines, and ${shapes.length} and ${edges.length} in the file`);
        for (const shape of shapes) {
          const id = shape.getAttribute(process ? 'bpmnElement' : 'dmnElementRef'), bounds = all('Bounds', shape)[0];
          const first = parts.find((e) => e.dataset.id === id)?.querySelector('.ui-shape, .ui-shape-line')?.getBBox();
          if (!first || Math.abs(first.x - bounds.getAttribute('x')) > 1 || Math.abs(first.y - bounds.getAttribute('y')) > 1) found.push(`${name}: ${id} is not in its place`);
        }
        for (const edge of edges) {
          const id = edge.getAttribute(process ? 'bpmnElement' : 'dmnElementRef'), want = all('waypoint', edge).map((e) => [+e.getAttribute('x'), +e.getAttribute('y')]);
          const path = lines.find((e) => e.dataset.id === id).querySelector('.ui-line'), ends = [path.getPointAtLength(0), path.getPointAtLength(path.getTotalLength())];
          if ([want[0], want.at(-1)].some(([x, y], at) => Math.hypot(ends[at].x - x, ends[at].y - y) > 1)) found.push(`${name}: the line ${id} ends elsewhere`);
        }
        if (one.dataset.missed) found.push(`${name}: ${one.dataset.missed} lines do not touch their parts`);
      }
      return found;
    })()"""
    for page, kind, count in (("process-diagram", "ui-process-diagram", 3), ("decision-table", "ui-decision", 3)):
        for width in (1440, 820, 390):
            tab.size(width)
            visit(tab, f"index.html#/{page}")
            expect(f"{page} at {width}: drawn", drawn.format(kind, count), 15)
            report(f"{page} at {width}", tab.run(places))
            for theme in THEMES:
                tab.run(f"themes.choose('{theme}')")
                tab.run("settled()")  # buttons change their colour slowly
                report(f"{page} at {width}, {theme}", tab.run("contrastProblems()") + tab.run("widthProblems()") + tab.take())
            tab.run("themes.choose('solarized-light')")

    # ---- a process
    tab.size(1440)
    visit(tab, "index.html#/process-diagram")
    expect("the process is there", drawn.format("ui-process-diagram", 3), 15)
    expect("what has no sign is a labelled box and is named", "(() => { const one = document.querySelector('#process-all'), part = one.querySelector('[data-id=meeting]'); return part.textContent.includes('Meet at the gate') && one.querySelector('.ui-diagram-notes').textContent.includes('choreographyTask (1)') && one.reading.unknown === 1; })()")
    expect("the list names every part and where it leads", "(() => { const rows = [...document.querySelectorAll('#process-all .ui-diagram-list tbody tr')].map((e) => [...e.children].map((c) => c.textContent).join('|')); return rows.some((e) => e.includes('|Check the request|Known customer?')) && rows.some((e) => e.startsWith('choreographyTask|')); })()")
    expect("no name in a shape is cut", "![...document.querySelectorAll('#process-all .ui-diagram text')].some((e) => e.textContent.includes('…'))")
    chosen = "document.querySelector('#process-all .ui-part[data-chosen]')?.dataset.id"
    tab.run("document.querySelector('#process-all .ui-part[tabindex=\"0\"]').focus()")
    expect("the walk begins at a start", f"['request', 'low'].includes({chosen})")
    tab.run("document.querySelector('#process-all [data-id=check]').focus()")
    for key, code, where in (("ArrowRight", 39, "known"), ("ArrowRight", 39, "papers"), ("ArrowDown", 40, "price"), ("ArrowLeft", 37, "known"), ("ArrowLeft", 37, "check")):
        tab.key(key, code)
        expect(f"{key} leads to {where}", f"{chosen} === '{where}' && document.activeElement.dataset.id === '{where}'")
    expect("the words say what it is, where it comes from and where it leads", "(() => { const said = document.querySelector('#process-all .ui-chart-value').textContent; return ['Check the request (task for a person).', 'Name, machine and dates must be there.', 'From Request comes in.', 'To Known customer?.'].every((e) => said.includes(e)); })()")
    scale = "Number(document.querySelector('#process-all .ui-diagram').dataset.scale)"
    tab.run("document.querySelector('#process-all [aria-label=\"The whole picture\"]').click()")
    expect("the whole picture fits", f"{scale} < 1 && (() => {{ const e = document.querySelector('#process-all .ui-diagram-place'); return e.scrollWidth <= e.clientWidth + 1 && e.scrollHeight <= e.clientHeight + 1; }})()")
    before = tab.run(scale)
    tab.run("document.querySelector('#process-all [aria-label=Larger]').click()")
    expect("larger is larger", f"{scale} > {before}")
    expect("the second picture of the file can be chosen", "(() => { const one = document.querySelector('#process-all'), choice = one.querySelector('select'); choice.value = '1'; choice.dispatchEvent(new Event('change')); return one.querySelectorAll('.ui-part').length === 3 && one.textContent.includes('Mend it'); })()")

    # ---- decisions
    visit(tab, "index.html#/decision-table")
    expect("the decisions are there", drawn.format("ui-decision", 3), 15)
    expect("every rule is a row, and the way to choose is said in words", "(() => { const one = document.querySelector('#price'); return [...one.querySelectorAll('.ui-decision-table')].map((e) => e.tBodies[0].rows.length).join() === '3,3' && one.textContent.includes('All rules that fit count. Their results are added up.') && one.textContent.includes('The first rule that fits counts') && document.querySelector('#deposit').textContent.includes('Exactly one rule fits.'); })()")
    expect("rules that are no table are shown as text", "document.querySelector('#price').textContent.includes('floor(amount + 0.5)') && document.querySelectorAll('#price .ui-rule').length === 4")
    tab.run("document.querySelector('#price .ui-part[data-id=extras]').dispatchEvent(new MouseEvent('click', { bubbles: true }))")
    expect("a decision in the picture leads to its rules", "document.activeElement.id === 'price-extras'")
    tab.take()

    # ---- files that are wrong, odd or hostile
    def shown(kind, text, name="file"):
        return tab.run(f"""(() => {{ document.querySelector('#probe')?.remove(); const one = document.createElement('{kind}'); one.id = 'probe'; document.querySelector('main').append(one);
          one.show({json.dumps(text)}, '{name}'); return [one.dataset.state, one.textContent, one.querySelectorAll('.ui-part').length, one.dataset.missed ?? '0', one.querySelectorAll('script, img, b, iframe').length]; }})()""")
    bpmn, dmn = "ui-process-diagram", "ui-decision"
    no_places = large[:large.index("  <bpmndi:BPMNDiagram")] + "</bpmn:definitions>"
    moved = large.replace('<di:waypoint x="330" y="260"/>', '<di:waypoint x="310" y="260"/>')
    ugly = large.replace("Check the request", "&lt;img src=x onerror=alert(1)&gt; &lt;b&gt;bold&lt;/b&gt;").replace("Customer", "W" * 400)
    for case, kind, text, state, says in (
        ("half a file", bpmn, large[:3000], "wrong", "not complete XML"), ("another kind of file", bpmn, decisions, "wrong", "but not BPMN"), ("a process for the decisions", dmn, large, "wrong", "but not DMN"),
        ("a document type", bpmn, large.replace("<bpmn:definitions", '<!DOCTYPE x [<!ENTITY a "aaaa">]><bpmn:definitions', 1), "wrong", "document type"), ("nothing", dmn, "", "wrong", "not complete XML"),
        ("too much", bpmn, " " * (5 * 1024 * 1024 + 1), "wrong", "larger than 5 MB"), ("no coordinates", bpmn, no_places, "drawn", "has no coordinates"), ("a line that ends elsewhere", bpmn, moved, "drawn", "1 line does not end at the edge"),
        ("words that look like code", bpmn, ugly, "drawn", "<img src=x onerror=alert(1)>"),
        ("a list as a type, a table without conditions", dmn, (FOLDER / "diagrams" / "list-without-places.dmn").read_text("utf-8"), "drawn", "Weights a list of (number)"),
        ("only inputs", dmn, (FOLDER / "diagrams" / "inputs-only.dmn").read_text("utf-8"), "drawn", "There is no decision in it"),
        ("a rule that is too short", dmn, decisions.replace("<inputEntry>", "<left>", 1).replace("</inputEntry>", "</left>", 1), "drawn", "has 1 conditions"),
    ):
        if text in (large, decisions) and state == "drawn":
            report("diagram", [f"{case}: the test changed nothing"])
        got = shown(kind, text)
        if got[0] != state or says not in got[1]:
            report("diagram", [f"{case}: {got[0]}, {got[1][:200]}"])
        if got[4]:
            report("diagram", [f"{case}: words of the file became elements"])
        if case == "no coordinates" and (got[2] or "Check the request" not in got[1]):
            report("diagram", ["without coordinates there is no list"])
        report(f"diagram, {case}", tab.run("widthProblems()") + tab.take())
    tab.run(f"""(() => {{ const one = document.querySelector('#own'), input = one.querySelector('input'), data = new DataTransfer();
      data.items.add(new File([{json.dumps(decisions)}], 'mine.dmn')); input.files = data.files; input.dispatchEvent(new Event('change')); }})()""")
    expect("a file of the visitor is shown", "document.querySelectorAll('#own .ui-decision-table').length === 2")

    # ---- slides
    for page, slide in (("process-diagram", "walk-lending"), ("decision-table", "table-deposit")):
        visit(tab, f"index.html#/{page}")
        expect(f"{page}: the page form", f"!!document.querySelector('ui-frames .ui-forms') && document.querySelector('#{slide} > :last-child').dataset.state === 'drawn'", 15)
        visit(tab, f"index.html?form=slides#/{page}")
        expect(f"{page}: the slide", f"(window.deck = document.querySelector('ui-frames')?.deck)?.getCurrentSlide()?.id === '{slide}'", 15)
        for theme in THEMES:
            tab.run(f"themes.choose('{theme}')")
            report(f"{page} as a slide, {theme}", tab.run(f"""(async () => {{ await settled(); const slide = deck.getCurrentSlide(), frame = slide.getBoundingClientRect();
              return [...slide.querySelectorAll('*')].filter((e) => {{ const r = e.getBoundingClientRect(); return r.width && e.checkVisibility() && (r.bottom > frame.bottom + 1 || r.right > frame.right + 1); }}).slice(0, 4).map((e) => `cut off: ${{e.localName}}.${{e.getAttribute('class')}}`); }})()""") + tab.run("contrastProblems()") + tab.take())
        tab.run("themes.choose('solarized-light')")
    tab.size(1280, 762)
    tab.send("Emulation.setEmulatedMedia", features=[{"name": "prefers-reduced-motion", "value": "no-preference"}])
    visit(tab, "index.html?form=slides#/process-diagram")
    expect("the slide to walk", "(window.deck = document.querySelector('ui-frames')?.deck)?.getCurrentSlide()?.querySelectorAll('.fragment').length === 7", 15)
    walked = "[...document.querySelectorAll('.present .ui-part[data-walked]')].map((e) => e.dataset.id).sort().join()"
    tab.run("deck.next()")
    tab.run("deck.next()")
    expect("two steps reach two parts", f"{walked} === 'asked,look' && document.querySelector('.present .ui-chart-value').textContent.startsWith('Look for the machine')")
    tab.run("deck.prev()")
    expect("a step back takes one away", f"{walked} === 'asked'")
    tab.send("Emulation.setEmulatedMedia", features=[])
    report("diagram", tab.take())


def definition_checks(tab):
    """Definitions say who said them, stand there word for word, can be read on any picture, and are refused when they are too long."""
    expect = expecting(tab)
    recorded = {(one["address"], one["text"]) for one in json.loads((FOLDER / "quotations.json").read_text("utf-8"))}
    data = json.loads((FOLDER.parent / "public/fixtures/data/ci-cd.json").read_text("utf-8"))
    said = [one for term in data["terms"] for one in (term, term.get("second")) if one] + [side for comparison in data["comparisons"] for side in comparison["sides"]]
    report("quotations", [f"not as in its source: {piece[:60]}" for one in said if "source" in one for piece in map(str.strip, one["text"].split("[...]")) if piece and (one["source"]["href"], piece) not in recorded])

    ready = "document.querySelector('ui-frames')?.dataset.ready === 'slides' && !!(window.deck = document.querySelector('ui-frames').deck)"
    tab.size(1280, 762)
    visit(tab, "patterns/ci-cd.html?form=slides")
    expect("the deck is ready", ready, 15)
    expect("every quotation shows its source, who, when and where", "[...document.querySelectorAll('.ui-said[data-kind=quotation]')].every((e) => e.querySelector('blockquote').textContent.startsWith('“') && /, (\\d+ )?\\w+ \\d{4}|without a date/.test(e.querySelector('figcaption').textContent) && e.querySelector('figcaption a').protocol === 'https:')")
    expect("definitions have 28 pixels or more, sources 16 or more", "[...document.querySelectorAll('.ui-said:not(.ui-second) > :is(blockquote, p)')].every((e) => parseFloat(getComputedStyle(e).fontSize) >= 28) && [...document.querySelectorAll('.ui-said > figcaption')].every((e) => parseFloat(getComputedStyle(e).fontSize) >= 16)")
    expect("the last slide names every source once", "(() => { const all = [...document.querySelectorAll('.ui-sources a')].map((e) => e.href); return all.length === 4 && new Set(all).size === 4 && [...document.querySelectorAll('.ui-said figcaption a')].every((e) => all.includes(e.href)); })()")
    expect("the notes come from the data", "deck.getSlideNotes(document.getElementById('continuous-delivery')).includes('CD stands for both')")

    # ---- step by step; this needs a browser that is allowed to move
    tab.send("Emulation.setEmulatedMedia", features=[{"name": "prefers-reduced-motion", "value": "no-preference"}])
    visit(tab, "patterns/ci-cd.html?form=slides")
    expect("ready with movement", ready, 15)
    seen = "[...deck.getCurrentSlide().querySelectorAll('.ui-definition-words > *')].filter((e) => !e.matches('.fragment:not(.visible)')).length"
    expect("first the term", f"{seen} === 2 && getComputedStyle(document.querySelector('.present .ui-said')).visibility === 'hidden'")
    tab.key("ArrowRight", 39)
    expect("then the definition", f"{seen} === 3")
    tab.key("ArrowRight", 39)
    expect("then what it is not", f"{seen} === 4")
    tab.key("ArrowLeft", 37)
    expect("and back", f"{seen} === 3 && deck.getCurrentSlide().id === 'continuous-integration'")
    tab.send("Emulation.setEmulatedMedia", features=[])

    # ---- on any picture: where words stand there is the ground colour and nothing else
    visit(tab, "patterns/ci-cd.html?form=slides#/continuous-delivery")
    expect("the slide with a picture", f"{ready} && deck.getCurrentSlide().id === 'continuous-delivery' && !!document.querySelector('.present ui-definition[data-picture=background] img')", 15)
    pictures = {"white": "<rect width='64' height='36' fill='%23fff'/>", "black": "<rect width='64' height='36'/>",
                "busy": "<defs><pattern id='p' width='2' height='2' patternUnits='userSpaceOnUse'><rect width='1' height='1' fill='%23fff'/><rect x='1' y='1' width='1' height='1' fill='%23f0f'/></pattern></defs><rect width='64' height='36'/><rect width='64' height='36' fill='url(%23p)'/>"}
    for theme in THEMES:
        tab.run(f"themes.choose('{theme}')")
        for name, drawing in pictures.items():
            address = f"data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 36' width='1280' height='720'>{drawing}</svg>"
            tab.run(f"(() => {{ const picture = document.querySelector('.present ui-definition img'); picture.src = {json.dumps(address)}; return picture.decode(); }})()")
            # The words without their letters: what is left is what they stand on.
            areas = tab.run("""(() => {
              const style = document.createElement('style'); style.id = 'bare';
              style.textContent = '.present ui-definition *:not(img) { color: transparent !important; text-decoration-color: transparent !important; border-color: transparent !important; }';
              document.head.append(style);
              return [...document.querySelectorAll('.present .ui-definition-words > *, .present .ui-credit')].map((e) => { const r = e.getBoundingClientRect(); return [r.x + 1, r.y + 1, r.width - 2, r.height - 2]; });
            })()""")
            for x, y, width, height in areas:
                shot = base64.b64decode(tab.send("Page.captureScreenshot", format="png", clip={"x": x, "y": y, "width": width, "height": height, "scale": 1})["data"])
                colours = tab.run(f"""(async () => {{
                  const picture = await createImageBitmap(await (await fetch('data:image/png;base64,{base64.b64encode(shot).decode()}')).blob());
                  const context = new OffscreenCanvas(picture.width, picture.height).getContext('2d'); context.drawImage(picture, 0, 0);
                  const all = new Uint32Array(context.getImageData(0, 0, picture.width, picture.height).data.buffer), ground = new OffscreenCanvas(1, 1).getContext('2d');
                  ground.fillStyle = getComputedStyle(document.body).getPropertyValue('--theme-ground'); ground.fillRect(0, 0, 1, 1);
                  const wanted = new Uint32Array(ground.getImageData(0, 0, 1, 1).data.buffer)[0];
                  return all.filter((one) => one !== wanted).length;
                }})()""")
                if colours:
                    report(f"{name} picture, {theme}", [f"{colours} dots behind the words are not the ground colour"])
            tab.run("document.getElementById('bare').remove()")
            report(f"{name} picture, {theme}", tab.run("contrastProblems()") + tab.take())
    tab.run("themes.choose('solarized-light')")
    tab.run("document.querySelector('.present ui-definition img').src = 'missing.svg'")
    expect("a picture that is missing leaves the plain slide", "!document.querySelector('.present ui-definition img, .present .ui-credit') && !document.querySelector('.present ui-definition').dataset.picture")
    tab.take()

    # ---- too long, and the same data elsewhere
    tab.run("""(async () => {
      const one = document.querySelector('.present ui-definition'), data = structuredClone(one.data);
      data.terms.find(({ id }) => id === 'continuous-delivery').text = 'Word '.repeat(300);
      one.data = data; deck.next(); deck.prev();
    })()""")
    expect("what is too long is refused, and not made smaller", "document.querySelector('.present ui-definition').textContent.includes('does not fit on one slide')")
    for query, pictures_wanted in (("", 1), ("&pictures=none", 0)):
        visit(tab, f"patterns/ci-cd.html?form=slides&print-pdf{query}")
        expect("five sheets are laid out", f"document.querySelectorAll('.pdf-page').length === 5 && document.querySelectorAll('.pdf-page ui-definition img').length === {pictures_wanted}", 15)
        sheets = [page.extract_text() for page in pypdf.PdfReader(io.BytesIO(base64.b64decode(tab.send("Page.printToPDF", preferCSSPageSize=True, printBackground=True)["data"]))).pages]
        if len(sheets) != 5 or any("cannot be shown" in sheet for sheet in sheets) or "Martin Fowler" not in sheets[0]:
            report("print", [f"{len(sheets)} sheets, and not the five slides: {[sheet[:40] for sheet in sheets]}"])
    tab.size(1440)
    visit(tab, "index.html#/dictionary")
    expect("the dictionary shows the same data with its sources", "document.querySelector('#dictionary-ci-cd [data-term=continuous-integration]')?.textContent.includes('Source: Martin Fowler, “Continuous Integration”, 18 January 2024')", 15)
    visit(tab, "index.html?form=slides#/definition-slide")
    expect("slides inside a page", f"{ready} && deck.getTotalSlides() === 4 && Math.abs(document.querySelector('ui-frames').offsetWidth / document.querySelector('ui-frames').offsetHeight - 16 / 9) < .02", 15)
    expect("a quotation without a source is refused", "document.querySelector('#definition-refused').textContent.includes('terms[0].source is missing')")
    report("definitions", tab.take())


def lesson_checks(tab):
    """Questions from a text file: every kind right and wrong, by keyboard alone, and nothing that cannot be read is hidden."""
    expect = expecting(tab)
    path = "patterns/lesson-with-questions.html"
    if assets_folder:
        folder = assets_folder / "packages/gift/0.1.0-alpha.1"
        for line in (folder / "SHA256SUMS").read_text("utf-8").split("\n")[:-1]:
            total, name = line.split("  ")
            if hashlib.sha256((folder / name).read_bytes()).hexdigest() != total:
                tab.problems.append(f"the package for questions: {name} was changed")
    for theme in THEMES:
        for width in (1440, 390):
            tab.size(width)
            visit(tab, path)
            tab.run(f"themes.choose('{theme}')")
            expect("the questions are there", "document.querySelectorAll('ui-quiz').length === 2 && document.querySelector('ui-quiz .ui-practice li') !== null", 10)
            tab.run("[...document.querySelectorAll('.ui-practice form')].forEach((form) => { const e = form.querySelector('input'); if (e.type === 'radio') e.checked = true; else e.value = '3'; form.requestSubmit(); })")
            report(f"{path}, {theme}, {width}", tab.run('layoutProblems()') + tab.run('widthProblems()') + tab.take())
    tab.run("themes.choose('solarized-light')")
    tab.size(1440)
    visit(tab, path)
    first = "document.querySelector('ui-quiz')"
    expect("eight questions of four kinds", f"[...{first}.querySelectorAll('li[data-kind]')].map((e) => e.dataset.kind).join() === 'choice,true-false,number,number,text,choice,true-false,text'", 10)
    expect("each has a fieldset with its question, and labels for its fields", f"[...{first}.querySelectorAll('li[data-kind]')].every((e) => e.querySelector('fieldset > legend').textContent.length > 10 && [...e.querySelectorAll('input')].every((one) => one.labels.length === 1))")
    expect("without an answer nothing is judged", f"(() => {{ const e = {first}.querySelector('li form'); e.requestSubmit(); return e.querySelector('.ui-answer').dataset.result === 'open' && e.querySelector('.ui-answer').textContent === 'Choose an answer first.' && {first}.querySelector('.ui-game-state').textContent === '8 questions.' }})()")
    answers = ((1, 2), ("0", "1"), ("2", "3"), ("3.2", "3.33"), ("0", "NULL"), (0, 2), ("0", "1"), ("the wind", "it was not counted in May"))
    for right in (0, 1):
        for at, pair in enumerate(answers):
            given = pair[right]
            tab.run(f"""(() => {{ const item = {first}.querySelectorAll('li[data-kind]')[{at}], form = item.querySelector('form'), written = form.querySelector('input[type=text]');
              const again = [...form.querySelectorAll('button')].find((e) => e.textContent === 'Try again'); if (!again.hidden) again.click();
              if (written) written.value = '{given}'; else form.querySelectorAll('input')[Number('{given}')].checked = true;
              form.requestSubmit(); }})()""")
            word = "✓ Right." if right else "✗ Not right."
            expect(f"question {at + 1}, answer {given!r}: {word}", f"(() => {{ const note = {first}.querySelectorAll('li[data-kind]')[{at}].querySelector('.ui-answer'); return note.dataset.result === '{'right' if right else 'wrong'}' && note.textContent.startsWith('{word}') && note.getAttribute('role') === 'status' }})()")
        expect("the count at the end", f"{first}.querySelector('.ui-game-state').textContent === 'All answered: {8 if right else 0} of 8 right.'")
    expect("feedback and explanation are shown", f"(() => {{ const words = {first}.querySelector('li .ui-answer').textContent; return words.includes('Only words say') && words.includes('An empty place has to say') }})()")
    tab.run(f"{first}.querySelector('.ui-practice > button').click()")
    expect("it can begin again", f"{first}.querySelector('.ui-game-state').textContent === '8 questions.' && !{first}.querySelector('.ui-answer[data-result]') && document.activeElement === {first}.querySelector('input')")
    # by keyboard alone: choose the third answer, go to the button, press it, try again
    for key, code in (("ArrowDown", 40), ("ArrowDown", 40), ("Tab", 9)):
        tab.key(key, code)
    expect("the Tab key leads from the answers to the button", "document.activeElement.textContent === 'Check'")
    tab.enter()
    expect("Enter checks the answer, and the focus stays in the question", f"{first}.querySelector('.ui-answer').dataset.result === 'right' && document.activeElement.textContent === 'Try again'")
    tab.enter()
    expect("and makes it open again", f"!{first}.querySelector('.ui-answer').dataset.result && document.activeElement === {first}.querySelector('input')")
    expect("a mistake in a file is shown with its line, and the rest works", "(() => { const e = document.querySelector('#broken'); return e.querySelector('[role=alert]').textContent.includes('Line 3: more than one answer is marked as right') && e.querySelectorAll('li[data-kind]').length === 1 })()")
    expect("text from a file is never code", "(async () => { const { parseGift } = await import('ui'); const e = document.createElement('ui-quiz'); document.body.append(e); e.data = parseGift('[plain]<img src=x onerror=alert(1)> is a picture. {T#<b>no</b>#<i>yes</i>}'); const fine = !e.querySelector('img') && e.querySelector('legend').textContent.includes('<img'); e.remove(); return fine })()")
    expect("data that is none is refused", "(() => { const e = document.createElement('ui-quiz'); document.body.append(e); e.data = { schema: 'questions/1', questions: [{ kind: 'essay' }], errors: [] }; const fine = e.textContent.includes('has the kind \"essay\"'); e.remove(); return fine })()")
    expect("the file to download is the one that is shown, byte for byte", """(async () => { const link = document.querySelector('.ui-files a[download]'); const data = new Uint8Array(await (await fetch(link.href)).arrayBuffer());
      const sum = [...new Uint8Array(await crypto.subtle.digest('SHA-256', data))].map((e) => e.toString(16).padStart(2, '0')).join(''), shown = new TextEncoder().encode(document.querySelector('#gift').code);
      return shown.length === data.length && shown.every((e, at) => e === data[at]) && link.parentElement.querySelector('code').textContent === sum })()""")
    expect("the page says what it is not", "document.querySelector('main').textContent.includes('For practice, not for exams.') && document.querySelector('main').textContent.includes('has not been tried yet')")
    report("lesson with questions", tab.take())


def cloud_checks(tab):
    """Words by their weight: no two share a dot of ink as the browser draws them, and on a slide the steps go forward and back."""
    expect = expecting(tab)
    # Every word is drawn alone on a canvas, with the size and the place of the picture; a dot with two owners is an overlap.
    overlaps = """((cloud) => { const svg = cloud.querySelector('.ui-cloud'), [width, height] = [svg.viewBox.baseVal.width, svg.viewBox.baseVal.height], style = getComputedStyle(svg);
      const pen = new OffscreenCanvas(width, height).getContext('2d', { willReadFrequently: true }), owner = new Map(), found = new Set();
      for (const text of svg.querySelectorAll('text')) { const m = text.transform.baseVal.consolidate().matrix, size = parseFloat(getComputedStyle(text).fontSize);
        pen.resetTransform(); pen.clearRect(0, 0, width, height); pen.setTransform(m.a, m.b, m.c, m.d, m.e, m.f); pen.font = `${style.fontWeight} ${size}px ${style.fontFamily}`; pen.fillText(text.textContent, 0, 0);
        const word = cloud.cloud.placed.find((one) => one.text === text.textContent); if (word.size !== size) found.add(word.text + ' has the size ' + size + ' and not ' + word.size);
        const drawn = text.getBoundingClientRect(), box = svg.getBoundingClientRect(), scale = box.width / width || 1; if (Math.abs((word.upright ? drawn.height : drawn.width) / scale - (word.upright ? word.height : word.width)) > size * .25 + 4) found.add(word.text + ' is drawn in another size than it was measured');
        const [left, top, wide, high] = [Math.max(0, word.left - 2), Math.max(0, word.top - 2), word.width + 4, word.height + 4], dots = pen.getImageData(left, top, wide, high).data;
        for (let at = 0; at < wide * high; at++) if (dots[at * 4 + 3] > 127) { const cell = (top + Math.floor(at / wide)) * width + left + at % wide; if (owner.has(cell)) found.add(word.text + ' lies on ' + owner.get(cell)); owner.set(cell, word.text); } }
      return [...found]; })"""
    for theme in THEMES:
        for width in (1440, 390):
            tab.size(width)
            visit(tab, "index.html#/word-cloud")
            tab.run(f"themes.choose('{theme}')")
            expect("the clouds are drawn", "[...document.querySelectorAll('ui-word-cloud')].every((e) => e.querySelectorAll('.ui-cloud text').length > 60)", 10)
            tab.run("settled()")
            report(f"word cloud, {theme}, {width}", tab.run(f"[...document.querySelectorAll('ui-word-cloud')].flatMap({overlaps})") + tab.run("contrastProblems()") + tab.take())
    tab.size(1440)
    visit(tab, "index.html#/word-cloud")
    tab.run("themes.choose('solarized-light')")
    one = "document.querySelector('#cloud')"
    drawn = f"{one}.querySelector('.ui-cloud').outerHTML"
    expect("every word is drawn or named, and all are in the table", f"{one}.cloud.placed.length + {one}.cloud.left.length === 120 && {one}.querySelectorAll('.ui-cloud text').length === {one}.cloud.placed.length && {one}.querySelectorAll('details tbody tr').length === 120", 10)
    found = tab.run(f"(() => {{ const {{ placed, filled }} = {one}.cloud; return {{ filled, upright: placed.filter((e) => e.upright).length, first: placed[0].upright, inside: placed.filter((a) => placed.some((b) => a !== b && a.left > b.left && a.top > b.top && a.left + a.width < b.left + b.width && a.top + a.height < b.top + b.height)).length }} }})()")
    print(f"  word cloud: ink covers {found['filled']:.0%}, {found['upright']} words upright, {found['inside']} inside the box of another", flush=True)
    if found["filled"] < .4 or found["first"] or not 25 <= found["upright"] <= 65 or not found["inside"]:
        tab.problems.append(f"the cloud is not as dense or as mixed as it has to be: {found}")
    expect("links can be reached, in the picture and below it", f"[...{one}.querySelectorAll('.ui-cloud a')].map((e) => e.textContent).join() === 'drawer,missing' && {one}.querySelectorAll('.ui-cloud-links a').length === 2")
    before = tab.run(drawn)
    tab.size(700)
    expect("another width, another picture", f"{drawn} !== {json.dumps(before)}", 5)
    report("word cloud, after another width", tab.run(f"{overlaps}({one})"))
    tab.size(1440)
    expect("and the first one again", f"{drawn} === {json.dumps(before)}", 5)
    control = "((name, value) => { const e = document.querySelector('#cloud-controls').elements[name]; e.value = value; e.dispatchEvent(new Event('change', { bubbles: true })); })"
    for name, value, text, test in (
        ("power", "0", "the power 0 makes all words equal", f"new Set({one}.cloud.placed.map((e) => e.size)).size === 1"), ("power", "0.7", "back to the first picture", f"{drawn} === {json.dumps(before)}"),
        ("vertical", "0", "no word upright", f"{one}.cloud.placed.every((e) => !e.upright)"), ("vertical", "0.35", "upright again", f"{drawn} === {json.dumps(before)}"),
        ("shape", "ellipse", "an ellipse leaves the corners free", f"{one}.cloud.placed.every((e) => Math.hypot((e.left + e.width / 2) / {one}.querySelector('svg').viewBox.baseVal.width * 2 - 1, (e.top + e.height / 2) / {one}.querySelector('svg').viewBox.baseVal.height * 2 - 1) < 1)"), ("shape", "rectangle", "a rectangle again", f"{drawn} === {json.dumps(before)}"),
        ("colour-by", "group", "colours by group have a key", f"{one}.querySelectorAll('.ui-cloud-key li').length === 4"), ("colour-by", "weight", "colours by weight: the heaviest and the lightest differ", f"(() => {{ const all = [...{one}.querySelectorAll('.ui-cloud text')]; return getComputedStyle(all[0]).color !== getComputedStyle(all.at(-1)).color }})()"), ("colour-by", "word", "colours by word again", f"{drawn} === {json.dumps(before)}"),
        ("colours", "#eee8d5 #b3211f", "a colour that cannot be read is reported", f"{one}.querySelector('.ui-cloud-weak')?.textContent.includes('#eee8d5')"), ("colours", "#19608f #b3211f", "two good ones are not", f"!{one}.querySelector('.ui-cloud-weak') && new Set([...{one}.querySelectorAll('.ui-cloud text')].map((e) => getComputedStyle(e).color)).size === 2"), ("colours", "", "the colours of the theme again", f"{drawn} === {json.dumps(before)}"),
        ("words", "50", "fewer words, and it says so", f"{one}.cloud.placed.length === 50 && {one}.querySelector('.ui-cloud-rest').textContent.startsWith('The 50 heaviest of 120')"), ("words", "120", "all words again", f"{drawn} === {json.dumps(before)}"),
    ):
        tab.run(f"{control}({json.dumps(name)}, {json.dumps(value)})")
        expect(text, test, 5)
        report(f"word cloud, {name} {value}", tab.run(f"{overlaps}({one})"))
    tab.run("document.querySelector('#cloud-controls').elements.seed.click()")
    expect("arranged anew", f"{one}.getAttribute('seed') === '2' && {drawn} !== {json.dumps(before)}", 5)
    tab.run("(() => { document.querySelector('#count-text').value = 'Öfen Öfen und Ofen'; document.querySelector('#count-language').value = 'de'; document.querySelector('#count-form').requestSubmit(); })()")
    expect("the words of a text are counted", "[...document.querySelectorAll('#counted .ui-cloud text')].map((e) => e.textContent).join() === 'Öfen,Ofen'")
    took = tab.run("(async () => { const e = document.createElement('ui-word-cloud'); e.setAttribute('height', '560'); const box = document.createElement('div'); box.style.width = '1180px'; box.append(e); document.querySelector('main').append(box); const data = await (await fetch('fixtures/data/word-cloud.json')).json(), times = []; for (let n = 0; n < 5; n++) { const start = performance.now(); e.data = data; times.push(performance.now() - start); } box.remove(); return times })()")
    print(f"  word cloud: 120 words in 1180 x 560 drawn in {', '.join(f'{one:.0f}' for one in took)} ms", flush=True)
    if min(took) > 1000:
        tab.problems.append(f"120 words took {min(took):.0f} ms")
    report("word cloud", tab.take())

    # ---- on a slide
    part = "document.querySelector('#words ui-word-cloud')"
    seen = f"[...{part}.querySelectorAll('.ui-cloud text')].filter((e) => getComputedStyle(e).visibility === 'visible').length"
    # The PC that runs the test may have less movement switched on itself; then there are no steps.
    tab.send("Emulation.setEmulatedMedia", features=[{"name": "prefers-reduced-motion", "value": "no-preference"}])
    visit(tab, "patterns/presentation.html")
    expect("the deck is ready", "window.deck && document.documentElement.dataset.ready === 'slides'", 15)
    tab.run(f"deck.configure({{ transition: 'none' }}), window.made = 0, new MutationObserver(() => window.made++).observe({part}, {{ childList: true, subtree: true }})")
    tab.run("location.hash = '#/words'")
    expect("the cloud is calculated when its slide comes, and is empty at first", f"deck.getCurrentSlide().id === 'words' && {part}.querySelectorAll('.ui-cloud text').length > 30 && {seen} === 0", 10)
    report("word cloud on a slide", tab.run(f"{overlaps}({part})"))
    steps = []
    for _ in range(4):
        tab.key("ArrowRight", 39)
        time.sleep(.2)
        steps.append(tab.run(seen))
    whole = tab.run(f"{part}.querySelectorAll('.ui-cloud text').length")
    if steps != sorted(set(steps)) or steps[-1] != whole:
        tab.problems.append(f"the groups appear as {steps} of {whole} words")
    tab.key("ArrowLeft", 37)
    time.sleep(.2)
    if tab.run(seen) != steps[2]:
        tab.problems.append(f"one step back shows {tab.run(seen)} words and not {steps[2]}")
    tab.run("window.made = 0")
    tab.run("deck.slide(0)")
    time.sleep(.3)
    tab.run("location.hash = '#/words'")
    expect("a second visit calculates nothing anew", "deck.getCurrentSlide().id === 'words' && window.made === 0")
    tab.size(390)
    expect("a phone gets a cloud of its own", f"window.made > 0 && {part}.querySelectorAll('.ui-cloud text').length > 5", 5)
    report("word cloud on a slide, 390", tab.run(f"{overlaps}({part})") + tab.take())
    tab.size(1440)
    visit(tab, "patterns/presentation.html#/words")
    expect("it can be the first slide", f"window.deck && {part}.querySelectorAll('.ui-cloud text').length > 30", 15)
    tab.send("Emulation.setEmulatedMedia", features=[{"name": "prefers-reduced-motion", "value": "reduce"}])
    visit(tab, "patterns/presentation.html#/words")
    expect("with less movement everything is there at once", f"window.deck && {part}.querySelectorAll('.ui-cloud text').length > 30 && {seen} === {part}.querySelectorAll('.ui-cloud text').length", 15)
    tab.send("Emulation.setEmulatedMedia", features=[])
    visit(tab, "patterns/presentation.html?print-pdf")
    expect("and in the view for printing", f"window.deck && {part}.querySelectorAll('.ui-cloud text').length > 30 && {seen} === {part}.querySelectorAll('.ui-cloud text').length", 15)
    report("word cloud on a slide", tab.take())


def look_checks(tab):
    """Every layout looks as it did when somebody last looked at it: at 1440 x 900 and 390 x 844, in light and dark, at half the size.

    A picture is compared in blocks of 8 x 8 points. A block differs when its points differ by more than 10 of 255 on average; up to
    0.2 % of the blocks may. New pictures are a step of their own: --part look --update, and then look at them. They were taken on
    Windows; letters of the system, as in the views for other programs, look different elsewhere.
    """
    listed = json.load(urllib.request.urlopen(f"{assets_address}/ui/{versions['ui']}/layouts.json"))["layouts"]
    tab.send("Emulation.setEmulatedMedia", features=[{"name": "prefers-reduced-motion", "value": "reduce"}])
    LOOKS.mkdir(exist_ok=True)
    wanted, new = set(), 0
    for layout in listed:
        if layout["status"] != "implemented" or (options.only and layout["id"] not in options.only.split(",")):
            continue
        panel = layout["kind"] == "panel"
        for width, height in ((300, 480), (700, 250)) if panel else ((1440, 900), (390, 844)):
            for theme in ("light", "dark"):
                name = f"{layout['id']}-{width}-{theme}.png"
                wanted.add(name)
                tab.size(width, height)
                if panel:
                    tab.send("Page.navigate", url="about:blank")
                    tab.send("Page.navigate", url=f"{ADDRESS}patterns/{layout['id']}.html?{'scheme' if layout['id'] == 'studio-panel' else 'host'}={theme}")
                    tab.until("document.documentElement?.dataset.ready !== undefined", 20)
                else:
                    visit(tab, f"patterns/{layout['id']}.html")
                    tab.run(f"themes.choose('solarized-{theme}')")
                    tab.run("settled()")
                    tab.until("!document.querySelector('main ui-state[kind=loading], [aria-busy=true]')", 10)
                # what is different each time: the hour in the console
                tab.run("document.head.append(Object.assign(document.createElement('style'), { textContent: 'ui-console time { visibility: hidden } * { caret-color: transparent !important; transition: none !important; animation: none !important }' })), document.fonts.ready.then(() => scrollTo(0, 0))")
                shot = lambda: tab.send("Page.captureScreenshot", format="png", clip={"x": 0, "y": 0, "width": width, "height": height, "scale": 0.5})["data"]  # noqa: E731,B023
                time.sleep(.3)
                now, before = shot(), None
                for _ in range(10):  # until nothing moves any more
                    time.sleep(.2)
                    now, before = shot(), now
                    if now == before:
                        break
                tab.problems = [one if ".png: " in one else f"{name}: {one}" for one in tab.problems]
                file = LOOKS / name
                if options.update:
                    if not file.exists() or file.read_bytes() != base64.b64decode(now):
                        file.write_bytes(base64.b64decode(now))
                        new += 1
                    continue
                if not file.exists():
                    tab.problems.append(f"{name}: there is no reference picture")
                    continue
                result = tab.run(f"{COMPARE}({json.dumps([base64.b64encode(file.read_bytes()).decode(), now, BLOCK, UNLIKE])})")
                if "size" in result:
                    tab.problems.append(f"{name}: another size, {result['size']}")
                elif result["share"] > OTHER:
                    away = pathlib.Path(tempfile.gettempdir()) / f"look-{name}"
                    away.write_bytes(base64.b64decode(now))
                    tab.problems.append(f"{name}: {result['share']:.2%} looks different, between {result['from']} and {result['to']}; how it looks now: {away}")
    tab.send("Emulation.setEmulatedMedia", features=[])
    if not options.only:
        for file in LOOKS.glob("*.png"):
            if file.name not in wanted:
                if options.update:
                    file.unlink()
                else:
                    tab.problems.append(f"{file.name}: no layout has this picture")
    report("looks", tab.take())
    print(len(wanted), f"pictures of layouts, {new} new" if options.update else "pictures of layouts compared", flush=True)


def picture_checks(tab):
    """The made-up screenshots: list, files and metadata agree; the page reads them; damaged ones are refused."""
    expect = expecting(tab)
    get = lambda name: urllib.request.urlopen(f"{ADDRESS}fixtures/screenshots/{name}").read()  # noqa: E731
    listed, found = json.loads(get("index.json")), []
    for picture in listed["pictures"]:
        data = get(picture["file"])
        parts, at = {}, 8
        while at < len(data):
            size, = struct.unpack(">I", data[at:at + 4])
            parts.setdefault(data[at + 4:at + 8], []).append(data[at + 8:at + 8 + size])
            at += 12 + size
        rows, stride = zlib.decompress(b"".join(parts[b"IDAT"])), picture["width"] * 3
        before, pixels = bytes(stride), hashlib.sha256()
        for row in range(picture["height"]):  # every row is stored as the difference to the one above it
            line = rows[row * (stride + 1) + 1:(row + 1) * (stride + 1)]
            before = bytes((a + b) & 255 for a, b in zip(line, before))
            pixels.update(before)
        inside = json.loads(parts[b"iTXt"][0].split(b"\0\0\0\0\0", 1)[1])
        details = inside["details"]
        if not (hashlib.sha256(data).hexdigest() == picture["sha256"] and len(data) == picture["bytes"]
                and pixels.hexdigest() == picture["pixelsSha256"] == inside["image"]["pixelsSha256"]):
            found.append(f"{picture['file']}: a checksum is wrong")
        if (details["subject"], details["theme"], details["layout"], inside["schemaVersion"], details.get("replaces", {}).get("id")) != (
                {"name": picture["subject"], "version": picture["subjectVersion"]}, picture["theme"], picture["layout"], picture["formatVersion"], picture["replaces"]):
            found.append(f"{picture['file']}: list and metadata differ")
    series = {}
    for picture in listed["pictures"]:
        series.setdefault(picture["subject"], []).append(picture["subjectVersion"])
    if sum(versions_ == ["1.0.0", "1.1.0", "2.0.0"] for versions_ in series.values()) < 2:
        found.append("fewer than two series")
    report("pictures", found)

    count, cards = len(listed["pictures"]), "document.querySelectorAll('.ui-records article').length"
    tab.size(1440)
    visit(tab, "screenshots.html")
    expect("all pictures are listed", f"{cards} === {count}", 15)
    for theme in THEMES:
        tab.run(f"themes.choose('{theme}')")
        for address in ("#/", "#/record/table-2.0.0"):
            tab.size(1440)
            tab.run(f"location.hash = '{address}'")
            expect("the page is complete", "[...document.querySelectorAll('ui-artifact')].filter((e) => !e.closest('dialog')).every((e) => e.dataset.state)", 15)
            tab.run("for (const image of document.images) image.loading = 'eager'; document.getElementById('own-picture').hidden = true; settled()")
            problems = [problem for problem in tab.run("layoutProblems()") if problem.strip() != "empty picture:"]  # the place for an own picture
            for width in WIDTHS:
                tab.size(width)
                problems += tab.run("widthProblems()")
            report(f"screenshots {address}, {theme}", problems + tab.take())
    tab.run("themes.choose('solarized-light')")
    tab.size(1440)
    expect("metadata is read from the picture and matches", "document.querySelector('main ui-artifact').dataset.state === 'match'", 15)
    expect("the series stands side by side", "document.querySelectorAll('.series img').length === 3")
    expect("there is a download", "document.querySelector('main a[download]').getAttribute('download') === 'table-2.0.0.png'")
    tab.run("location.hash = '#/'")
    tab.run("document.querySelector('ui-filters [name=subjectVersion][value=\"2.0.0\"]').click()")
    expect("filter by the version of the thing", f"{cards} === 2")
    tab.run("document.querySelector('ui-filters [value=solarized-dark]').click()")
    expect("and by theme", f"{cards} === 1")
    found = tab.run("artifactProblems()")
    expect("nothing of an own picture is sent", "!performance.getEntriesByType('resource').some((e) => e.initiatorType === 'fetch' && !/index\\.json|schema\\.json|\\.svg|\\.png|layouts\\.js/.test(e.name))")
    report("pictures", found + tab.take())
    print(count, "pictures", flush=True)


def source_checks(tab):
    """A website's own files: a stand-in that loads, and one that does not."""
    expect = expecting(tab)
    for kind, wanted in (("files", "components:own icons:own"), ("kit", "components:kit icons:kit"), ("icon", "components:free icons:kit"), ("missing", "components:free icons:free")):
        visit_before = f"patterns/webpage.html?sources={kind}"
        tab.send("Page.navigate", url=ADDRESS + visit_before)
        expect(f"{kind}: {wanted}", f"document.documentElement.dataset.uiSources === '{wanted}'", 15)
        if kind == "files":
            expect("the component comes from the own files", "performance.getEntriesByType('resource').some((e) => e.name.includes('/own/components/components/button/'))")
        # The icon of the brand shows where the icons have it; otherwise the free one stands there, and never an empty place.
        name = BRAND["name"] if kind == "icon" else BRAND["fallback"]
        expect(f"{kind}: the header shows {name}", f"(() => {{ const all = [...document.querySelectorAll('.ui-logo > *')]; return all.length === 1 && all[0].classList.contains('fa-{name}') && all[0].checkVisibility() && all[0].getBoundingClientRect().width > 8 }})()", 6)
        if kind == "missing":
            expect("the free component is there", "document.querySelector('wa-button').shadowRoot !== null")
            tab.problems = [problem for problem in tab.problems if "/own/none" not in problem and "ERR_ABORTED" not in problem]
        report(f"own {kind}", tab.take())


def answer(address):
    try:
        with urllib.request.urlopen(urllib.request.Request(address, headers={"User-Agent": "check"}), timeout=30) as reply:
            return reply.status
    except urllib.error.HTTPError as error:
        return error.code
    except OSError as error:
        return str(error)


def guide_checks(tab):
    """llms.txt, brand.md and tokens.json: every address answers, every version, token and layout exists."""
    get = lambda address: urllib.request.urlopen(address).read().decode()  # noqa: E731
    texts = {name: get(ADDRESS + name) for name in ("llms.txt", "brand.md", "tokens.json")}
    css = "".join(urllib.request.urlopen(f"{assets_address}/{path}").read().decode()
                  for path in (f"theme/{versions['theme']}/theme.css", f"ui/{versions['ui']}/tokens.css"))
    known = set(re.findall(r"--[\w-]+(?=:)", css))
    listed = json.load(urllib.request.urlopen(f"{assets_address}/ui/{versions['ui']}/layouts.json"))["layouts"]
    pages = set(tab.run("import('./site.js').then((site) => site.pages.map((page) => page.id))"))
    found, addresses = [], set()
    for name, text in texts.items():
        for token in set(re.findall(r"--(?:theme|ui|solarized)-[\w-]*\w", text)) - known:
            found.append(f"{name} names {token}, which does not exist")
        for folder, version in set(re.findall(r"assets\.cprima\.net/(\w+)/([^/\s\"]+)/", text)):
            if versions.get(folder) != version:
                found.append(f"{name} names {folder} {version}, the current one is {versions.get(folder)}")
        addresses |= set(re.findall(r"https://[^\s)\"`]+", text))
    # Addresses of other websites come from footer.json and nowhere else; this test does not visit them.
    shared = json.load(urllib.request.urlopen(f"{assets_address}/site/footer.json"))
    elsewhere = {shared["identity"]["url"]} | {link["href"] for group in shared["groups"].values() for link in group["links"].values() if "href" in link}
    for address in sorted(addresses):
        target, _, page = address.partition("#/")
        if page and page not in pages:
            found.append(f"llms.txt names the page {page}, which does not exist")
        for published, tested in ((PUBLISHED_SITE, ADDRESS.rstrip("/")), (PUBLISHED, assets_address)):
            if target.startswith(published):
                if (code := answer(target.replace(published, tested))) != 200:
                    found.append(f"{address} answers {code}")
                break
        else:
            if address not in elsewhere:
                found.append(f"an address nobody checks: {address}")
    # A link proves something only when the file behind it is about what the link says, without JavaScript.
    linked = re.findall(rf"- \[([^\]]+)\]\({re.escape(PUBLISHED_SITE)}/text/([\w-]+)\.md\)", texts["llms.txt"])
    for title, page in linked:
        text = get(f"{ADDRESS}text/{page}.md")
        if not text.startswith(f"# {title}\n") or len(text) < 250 or ("```" not in text and page not in ("all-layouts", "all-visualizations")):
            found.append(f"text/{page}.md does not say what its link promises ({title})")
    patterns = json.loads(get(f"{assets_address}/ui/{versions['ui']}/patterns.json"))["patterns"]
    for pattern in patterns:
        if pattern["id"] not in {page for _, page in linked}:
            found.append(f"llms.txt does not link the pattern {pattern['id']}")
        elif pattern["purpose"] not in get(f"{ADDRESS}text/{pattern['id']}.md") or pattern["rules"][0] not in get(f"{ADDRESS}text/{pattern['id']}.md"):
            found.append(f"text/{pattern['id']}.md lacks the purpose or the rules of {pattern['id']}")
    missing = pages - {page for _, page in linked} - {"start", "all-components", "example-screen", "checks", "brand-guide"}
    found += [f"llms.txt does not link the page {page}" for page in sorted(missing)]
    for layout in listed:
        if layout["status"] == "implemented" and f'data-layout="{layout["id"]}"' not in get(f"{ADDRESS}patterns/{layout['id']}.html"):
            found.append(f"patterns/{layout['id']}.html is not the layout")
        if f"`{layout['id']}`" not in texts["llms.txt"]:
            found.append(f"llms.txt does not name the layout {layout['id']}")
    for file in (FOLDER.parent / "public").rglob("*"):
        if file.suffix in (".html", ".js", ".md") and file.name != "assets.js":
            for folder, version in set(re.findall(r"assets\.cprima\.net/(theme|ui|webawesome|fontawesome)/([\d.]+[\w.-]*)", file.read_text("utf-8"))):
                if versions[folder] != version:
                    found.append(f"{file.name} names {folder} {version}")
        if file.suffix in (".html", ".js", ".md", ".json", ".txt") and re.search(r"[A-Z]:\\\\?\w|/home/|\\Users\\", file.read_text("utf-8")):
            found.append(f"{file.name} contains a path of a computer")
    head = re.search(r"```html\n(.*?)```", texts["llms.txt"], re.S)[1]
    if html.escape(head, False) not in html.escape((FOLDER.parent / "public/content/pages.html").read_text("utf-8"), False):
        found.append("the start page shows other lines for the head than llms.txt")
    report("guide", found)
    if not options.address:  # a page that consists of the block in llms.txt and nothing else
        Site.head = head.replace(PUBLISHED, assets_address)
        tab.open("start", True)  # a page that is left while it still loads reports requests that were broken off
        tab.send("Page.navigate", url=f"{ADDRESS}made-of-llms.html")
        expect = expecting(tab)
        expect("the block of llms.txt makes a page work", "document.querySelector('wa-button')?.shadowRoot && document.querySelector('ui-state strong') && window.noticed", 15)
        expect("its colours are those of the theme", "getComputedStyle(document.body).backgroundColor === 'rgb(253, 246, 227)' && getComputedStyle(document.querySelector('header')).backgroundColor === 'rgb(203, 75, 22)' && document.querySelector('theme-switcher select').options.length === 3")
        report("page made of llms.txt", tab.take())
    print(len(addresses), "addresses in llms.txt, brand.md and tokens.json", flush=True)
    if assets_folder:
        done = subprocess.run([sys.executable, FOLDER.parent / "tools" / "guide.py", assets_folder, "--check"], capture_output=True, text=True)
        report("guide", [done.stderr.strip()] if done.returncode else [])


def test(tab):
    helpers = (FOLDER / "check.js").read_text("utf-8")
    tab.send("Page.addScriptToEvaluateOnNewDocument", source=helpers)
    wanted = None
    tab.size(1440)
    tab.open("start", True)
    pages = tab.run("import('./site.js').then((site) => site.pages.map((page) => page.id))")
    wanted = [page for page in pages if not options.only or page in options.only.split(",")]
    parts = {
        "guide": guide_checks, "names": lambda _: colour_name_checks([FOLDER.parent] + ([assets_folder.parent] if assets_folder else [])), "icon": lambda _: brand_icon_checks(),
        "frame": frame_checks, "behaviour": behaviour_checks, "press": press_checks, "explorer": explorer_checks, "workbench": workbench_checks, "tools": tool_checks, "layout": layout_checks, "header": header_checks,
        "release": lambda _: release_checks(), "footer": footer_checks, "panel": panel_checks, "editor": editor_checks, "git": git_checks, "filter": filter_checks, "edge": edge_checks, "box": box_checks, "newspaper": newspaper_checks, "typeface": typeface_checks, "width": width_checks,
        "landing": landing_checks, "frames": frames_checks, "definition": definition_checks, "slidepicture": slide_picture_checks, "diagram": diagram_checks, "lesson": lesson_checks, "cloud": cloud_checks, "look": look_checks, "slide": slide_checks, "picture": picture_checks, **({"source": source_checks} if assets_folder else {}),
    }
    chosen = options.part.split(",") if options.part else []
    if unknown := set(chosen) - set(parts) - {"pages"}:
        sys.exit(f"there is no check called {', '.join(sorted(unknown))}; there are {', '.join(parts)}, pages")
    for name, check in parts.items():
        if not chosen or name in chosen:
            check(tab)
    if chosen and "pages" not in chosen:
        return
    tab.size(1440)
    tab.open("start", True)
    report("navigation", tab.run("navigationProblems()") + tab.take())
    if options.quick:
        return
    examples = 0
    for theme in THEMES:
        first = theme == THEMES[0]
        tab.run(f"themes.choose('{theme}')")
        for page in wanted:
            tab.size(WIDTHS[-1])
            try:
                tab.open(page, first)
                found = tab.run(f"pageProblems('{page}')")
                for width in WIDTHS:
                    tab.size(width)
                    found += tab.run("widthProblems()")
                if first:
                    examples += tab.run("document.querySelectorAll('.ui-demo').length")
                    tab.size(WIDTHS[-1])
                    found += tab.run("pressEverything()")
            except TimeoutError:
                sys.exit(f"{page}, {theme}: the browser gave no answer for a minute")
            report(f"{page}, {theme}", found + tab.take())
        print(f"{theme}: {len(wanted)} pages at {', '.join(map(str, WIDTHS))} pixels", flush=True)
    print(f"{examples} examples, {len(set(tab.requests.values()))} different addresses requested")


def pictures(tab):
    options.pictures.mkdir(parents=True, exist_ok=True)
    tab.send("Page.addScriptToEvaluateOnNewDocument", source=(FOLDER / "check.js").read_text("utf-8"))
    tab.open("start", True)
    pages = options.only.split(",") if options.only else tab.run("import('./site.js').then((site) => site.pages.map((page) => page.id))")
    for theme in THEMES[:2]:
        tab.run(f"themes.choose('{theme}')")
        for page in pages:
            for name, width in (("wide", 1440), ("phone", 390)):
                tab.size(width)
                if page.endswith(".html"):
                    visit(tab, page)
                    time.sleep(1.2)
                else:
                    tab.open(page, True)
                time.sleep(1.2)
                tab.picture(options.pictures / f"{pathlib.PurePath(page).stem}-{name}-{theme.split('-')[-1]}.png", True)
    print("pictures in", options.pictures)


failures = 0
servers = []


class Server(http.server.ThreadingHTTPServer):
    request_queue_size = 256  # a page asks for many files at once; the usual 5 would turn some away

    def handle_error(self, request, client_address):  # the browser left before the answer was complete
        if not isinstance(sys.exc_info()[1], ConnectionError):
            super().handle_error(request, client_address)


def serve(folder, kind):
    server = Server(("127.0.0.1", 0), functools.partial(kind, directory=folder))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    servers.append(server)
    return f"http://127.0.0.1:{server.server_port}"


loader = (FOLDER.parent / "public" / "assets.js").read_text("utf-8")
versions = dict(re.findall(r'(\w+): "(\d[\w.-]*)"', re.search(r"versions = \{(.*?)\}", loader).group(1)))
assets_folder = None
if options.assets and not options.assets.startswith("http"):
    assets_folder = pathlib.Path(options.assets).resolve()
    assets_address = serve(assets_folder, Assets)
else:
    assets_address = (options.assets or PUBLISHED).rstrip("/")
BRAND = json.load(urllib.request.urlopen(f"{assets_address}/ui/{versions['ui']}/brand.json"))["icon"]
ADDRESS = options.address or serve(FOLDER.parent / "public", Site) + "/"
ALLOWED = {urllib.parse.urlsplit(address).netloc for address in (ADDRESS, assets_address)}

with browser(options.browser, "--no-sandbox") as connection:
    (pictures if options.pictures else test)(Page(connection))
for server in servers:
    server.shutdown()
print(f"FAILED: {failures} problems" if failures else "all passed")
sys.exit(bool(failures))
