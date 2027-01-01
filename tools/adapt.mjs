// Runs the adapters of web-assets over the recorded answers, and writes what the pages use. A website does the same when it is
// published, with answers it has fetched; the browser of a visitor asks no registry.
//   node tools/adapt.mjs ../web-assets/public [--check]
import { existsSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { pathToFileURL } from "node:url";
import { resolve } from "node:path";

const root = new URL("../", import.meta.url);
const version = /ui: "([^"]+)"/.exec(readFileSync(new URL("public/assets.js", root), "utf8"))[1];
const from = (file) => import(pathToFileURL(resolve(process.argv[2], "ui", version, file)).href);
const { fromNuGet, fromNpm, fromPyPI, fromIssues, fromDiff } = await from("adapters.js");
const { checked } = await from("contracts.js");
const read = (name) => readFileSync(new URL(`samples/answers/${name}`, root), "utf8");

/** Downloads come from another place than the packages; here they are calculated from the name, so that they are always the same. */
const downloads = (ids) => Object.fromEntries(ids.filter((_, at) => at % 11 !== 4).map((id) => {
  const number = [...id].reduce((all, sign) => (all * 31 + sign.codePointAt(0)) % 99991, 7);
  return [id, Math.round(12 * 1.13 ** (number % 97))];
}));
const nuget = JSON.parse(read("nuget.json"));
const npm = JSON.parse(read("npm.json"));
const pypi = JSON.parse(read("pypi.json"));
const files = {
  "packages-nuget.json": fromNuGet(nuget, "Packages of the mill, from NuGet", downloads(nuget.map((one) => one.items[0].items[0].catalogEntry.id.toLowerCase()))),
  "packages-npm.json": fromNpm(npm, "Packages of the mill, from npm", downloads(npm.map((one) => one.name))),
  "packages-pypi.json": fromPyPI(pypi, "Packages of the mill, from PyPI", downloads(pypi.map((one) => one.info.name))),
  "issues.json": fromIssues(JSON.parse(read("issues.json")), "Issues and pull requests"),
  "changes.json": fromDiff(read("changes.diff"), "Say which line is wrong", "version 1.4.0", "version 2.0.0"),
};
const wrong = [];
for (const [name, data] of Object.entries(files)) {
  const file = new URL(`public/fixtures/data/${name}`, root);
  const text = `${JSON.stringify(data)}\n`;
  if (process.argv.includes("--check")) {
    if (!existsSync(file) || readFileSync(file, "utf8") !== text) wrong.push(name);
  } else {
    mkdirSync(new URL(".", file), { recursive: true });
    writeFileSync(file, text);
  }
}
for (const name of ["dictionary", "code", "trace", "course", "assessment"]) {
  const data = JSON.parse(readFileSync(new URL(`public/fixtures/data/${name}.json`, root), "utf8"));
  checked(data.contract.split("/")[0], data);
}
if (wrong.length) {
  console.error(`not as the adapters write them: ${wrong.join(", ")}`);
  process.exit(1);
}
const all = Object.values(files).flatMap((data) => data.packages ?? []);
console.log(`${all.length} packages with ${all.reduce((sum, one) => sum + one.releases.length, 0)} releases, ${files["issues.json"].events.length} issues, ${files["changes.json"].files.flatMap((file) => file.hunks.flatMap((hunk) => hunk.lines)).length} lines of changes`);
