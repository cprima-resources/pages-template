// Shows on the page whether everything really came from web-assets. A new website can delete this file.
const ASSETS = "https://assets.cprima.net/";
const list = document.getElementById("checks");

const loaded = (part) => performance.getEntriesByType("resource").some((e) => e.name.startsWith(ASSETS) && e.name.includes(part));

// Tries for 15 seconds, so a slow connection does not count as a fault.
async function until(test) {
  for (let i = 0; i < 75; i++) {
    try { if (await test()) return true; } catch { /* not there yet */ }
    await new Promise((done) => setTimeout(done, 200));
  }
  return false;
}

async function check(text, test) {
  const item = list.appendChild(document.createElement("li"));
  const state = item.appendChild(document.createElement("strong"));
  state.textContent = "checking";
  item.append(` ${text}`);
  const good = await until(test);
  state.textContent = good ? "works:" : "FAILED:";
  item.dataset.state = good ? "good" : "bad";
  return good;
}

const ground = () => getComputedStyle(document.documentElement).getPropertyValue("--theme-ground").trim();

const results = await Promise.all([
  check("theme colours", () => loaded("/theme.css") && ground() !== "" &&
    getComputedStyle(document.documentElement).getPropertyValue("--solarized-base3").trim() === "#fdf6e3"),
  check("theme switcher, with this website's own theme", () => window.themes.list.some((t) => t.id === "own") &&
    document.querySelector("theme-switcher select").options.length === window.themes.list.length),
  check("icon font", async () => {
    await document.fonts.load('900 1em "Font Awesome 7 Free"', "\uf015");
    return document.fonts.check('900 1em "Font Awesome 7 Free"', "\uf015") && loaded("/webfonts/");
  }),
  check("component", () => document.querySelector("wa-button").shadowRoot.querySelector("button, a") && loaded("/components/button/")),
  check("icon inside a component", () => document.querySelector("wa-icon").shadowRoot.querySelector("svg path") && loaded("/svgs/")),
]);
list.dataset.result = results.every(Boolean) ? "good" : "bad";
