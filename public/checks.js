// The page "Checks": tests in the reader's browser whether the styleguide says what is true. It compares brand facts and
// tokens with what the page really uses, and looks up where the files came from.
import { checkLayout, layouts, sources } from "ui";

const { address, at, versions } = window.assets;
const loaded = (part) => performance.getEntriesByType("resource").some((entry) => entry.name.startsWith(address) && entry.name.includes(part));
const value = (name) => getComputedStyle(document.documentElement).getPropertyValue(name).trim();
// The browser gives back "--ui-line" with the colour in it, and not with the name of the colour.
const meant = (size) => size.replace(/var\((--[\w-]+)\)/g, (_, name) => value(name));
const plainly = (size) => size.replace(/\b0\./g, ".");
const read = async (file) => {
  const answer = await fetch(file);
  if (!answer.ok) throw new Error(`${file}: ${answer.status}`);
  return answer;
};

// Tries for 15 seconds, so a slow connection does not count as a fault.
async function until(test) {
  for (let i = 0; i < 75; i++) {
    try { if (await test()) return true; } catch { /* not there yet */ }
    await new Promise((done) => setTimeout(done, 200));
  }
  return false;
}

/** Fills the list, and marks it with data-result="good" or "bad" at the end. */
export async function runChecks(list, sample) {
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
  const tokens = read("tokens.json").then((answer) => answer.json());
  tokens.catch(() => {}); // the checks that need it fail by themselves
  const results = await Promise.all([
    check("the values in tokens.json are the ones this page uses", async () => {
      const { roles, sizes } = await tokens;
      const theme = window.themes.shown;
      return loaded("/theme.css") && roles.every((role) => !role[theme] || value(role.token) === role[theme].value)
        && Object.entries(sizes).every(([name, size]) => name.startsWith("--ui-font") || plainly(value(name)) === plainly(meant(size)));
    }),
    check("white on solarized-orange is allowed for any text, solarized-base3 only for large or bold text", async () => {
      const { "solarized-orange": orange } = await tokens;
      const allowed = (name) => orange.contrast.find((row) => row.with === name).allowed_for;
      return allowed("white") === "any text" && allowed("solarized-base3") === "large or bold text only";
    }),
    check("tokens.json, llms.txt and this page name the same versions", async () => {
      const text = await (await read("llms.txt")).text();
      const named = [...text.matchAll(/assets\.cprima\.net\/(\w+)\/(\d[\w.-]*)\//g)]; // the shared footer has no version
      return named.length > 0 && named.every(([, name, version]) => versions[name] === version)
        && JSON.stringify((await tokens).versions) === JSON.stringify(versions);
    }),
    check("the brand guide can be read as text", async () => (await (await read("brand.md")).text()).startsWith("# Brand guide")),
    check("this page keeps to its layout", async () => (await checkLayout()).length === 0),
    check("every layout that is called ready has its page", async () => (await Promise.all((await layouts).layouts
      .filter((layout) => layout.status === "implemented")
      .map(async (layout) => (await (await read(`patterns/${layout.id}.html`)).text()).includes(`data-layout="${layout.id}"`)))).every(Boolean)),
    check("the list of themes, with the website's own", () => window.themes.list.some((theme) => theme.id === "own")
      && document.querySelector("theme-switcher select").options.length === window.themes.list.length),
    check("the typefaces of the brand", async () => {
      const faces = ["Linux Libertine", "Linux Biolinum", "Noto Sans Mono"];
      await Promise.all(faces.map((face) => document.fonts.load(`1em "${face}"`)));
      return faces.every((face) => [...document.fonts].some((entry) => entry.family.replaceAll('"', "") === face && entry.status === "loaded"))
        && getComputedStyle(document.body).fontFamily.startsWith('"Linux Libertine"');
    }),
    check("icon font", async () => {
      await document.fonts.load('900 1em "Font Awesome 7 Free"', "\uf015");
      return document.fonts.check('900 1em "Font Awesome 7 Free"', "\uf015") && loaded("/webfonts/");
    }),
    check("component", () => sample.querySelector("wa-button").shadowRoot.querySelector("button, a") && loaded("/components/button/")),
    check("icon inside a component", () => sample.querySelector("wa-icon").shadowRoot.querySelector("svg path") && loaded("/svgs/")),
    check("free icons and components are in use", async () => Object.values(await sources).every((origin) => origin === "free")
      && at.webawesome.startsWith(address)),
  ]);
  list.dataset.result = results.every(Boolean) ? "good" : "bad";
}
