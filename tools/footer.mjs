// Writes the finished footer into the pages of a website, so that it is there without JavaScript and when a file cannot be read.
//
// Run: node tools/footer.mjs WEB_ASSETS SITE [--release]
//
// WEB_ASSETS  the folder "public" of web-assets, or its address, https://assets.cprima.net
// SITE        the folder with the pages. They are changed; the workflow runs this on its own copy, and nothing of it is committed
// --release   also fails when something is not set yet, or a required link was removed without a reason
//
// It uses the same functions as the element <site-footer>: default, then footer.json of the website, then the JSON in the page.
import { mkdtempSync, readdirSync, readFileSync, rmSync, writeFileSync, existsSync } from "node:fs";
import { tmpdir } from "node:os";
import { join, relative, resolve } from "node:path";
import { pathToFileURL } from "node:url";

const [assets, site] = process.argv.slice(2).filter((word) => !word.startsWith("--"));
const release = process.argv.includes("--release");
if (!assets || !site) {
  console.error("node tools/footer.mjs WEB_ASSETS SITE [--release]");
  process.exit(2);
}
const version = /ui: "([^"]+)"/.exec(readFileSync(join(site, "assets.js"), "utf8"))[1];
const given = async (path) => {
  if (!/^https?:/.test(assets)) return readFileSync(join(assets, path), "utf8");
  const answer = await fetch(`${assets.replace(/\/$/, "")}/${path}`, { signal: AbortSignal.timeout(30_000) });
  if (!answer.ok) throw new Error(`${path}: answer ${answer.status}`);
  return answer.text();
};

// The functions are loaded from a folder of their own.
const folder = mkdtempSync(join(tmpdir(), "footer-"));
let data;
try {
  writeFileSync(join(folder, "package.json"), '{ "type": "module" }');
  for (const name of ["footer-data.js", "util.js"]) writeFileSync(join(folder, name), await given(`ui/${version}/${name}`));
  data = await import(pathToFileURL(join(folder, "footer-data.js")).href);
} finally { rmSync(folder, { recursive: true, force: true }); }

const problems = [];
const open = new Set();
const standard = data.readFooter(JSON.parse(await given("site/footer.json")));
problems.push(...standard.problems);
const own = join(site, "footer.json");
const website = existsSync(own) ? data.mergeFooter(standard.footer, { from: "website", data: JSON.parse(readFileSync(own, "utf8")) }) : standard;
if (website !== standard) problems.push(...website.problems);
problems.push(...data.footerGaps(website.footer).declare.map((gap) => `website: ${gap}`));

let written = 0;
const attribute = (text, name) => new RegExp(`(?:^|\\s)${name}="([^"]*)"`).exec(text)?.[1];
for (const file of readdirSync(site, { recursive: true }).filter((name) => name.endsWith(".html"))) {
  const path = resolve(site, file);
  const name = relative(site, path).replaceAll("\\", "/");
  const page = readFileSync(path, "utf8");
  if (!/^\s*<!doctype html>/i.test(page)) continue;
  const layout = attribute(/<html([^>]*)>/i.exec(page)?.[1] ?? "", "data-layout");
  const filled = page.replace(/<site-footer((?:\s[^>]*)?)>([\s\S]*?)<\/site-footer>/g, (_, attributes, inside) => {
    const script = /<script type="application\/json">([\s\S]*?)<\/script>/.exec(inside);
    const variant = attribute(attributes, "variant");
    let change = variant ? { schemaVersion: 1, variant } : undefined;
    if (script) {
      try { change = { ...JSON.parse(script[1]), ...(variant ? { variant } : {}) }; } catch (error) { problems.push(`${name}: ${error.message}`); }
    }
    const merged = change ? data.mergeFooter(website.footer, { from: name, data: change }) : website;
    if (change) problems.push(...merged.problems);
    data.footerGaps(merged.footer).open.forEach((one) => open.add(one));
    const kind = data.variantOf(merged.footer, layout, change);
    written += 1;
    return `<site-footer${attributes.replace(/\sdata-variant="[^"]*"/, "")} data-variant="${kind}">${script?.[0] ?? ""}${data.footerHtml(merged.footer, kind, { version, level: Number(attribute(attributes, "level") ?? 2) })}</site-footer>`;
  });
  if (filled !== page) writeFileSync(path, filled);
}
console.log(`${written} footers written`);
if (open.size) console.log(`open before a release: ${[...open].join(", ")}`);
for (const problem of problems) console.error(problem);
if (problems.length || (release && open.size)) process.exit(1);
