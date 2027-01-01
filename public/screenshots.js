// The page "Screenshots": the explorer of web-assets, filled with the pictures of fixtures/screenshots/index.json.
import { element, startExplorer } from "ui";

const FOLDER = "fixtures/screenshots/";
const load = async (file) => {
  const answer = await fetch(FOLDER + file);
  if (!answer.ok) throw new Error(`${file}: ${answer.status}`);
  return answer.json();
};
const ready = load("index.json").then(async (list) => ({ list, schema: await load(list.format.schema.split("/").at(-1)) }));
ready.catch(() => {}); // the explorer says it

let pictures = [];
let schemas = {};
const idOf = (picture) => picture.file.replace(/\.png$/, "");
const byRecord = (record) => pictures.find((picture) => idOf(picture) === record.id);
const shot = (picture) => element("img", {
  class: "shot", src: FOLDER + picture.file, width: picture.width, height: picture.height, alt: `Made-up screen: ${picture.title}`, loading: "lazy",
});
const versions = (picture) => element("dl", { class: "versions" },
  element("dt", {}, "Version of the pictured thing"), element("dd", {}, picture.subjectVersion),
  element("dt", {}, "Version of the metadata format"), element("dd", {}, `${picture.formatVersion} (proposal)`));
/** Lays the marks from the metadata over the picture, as soon as the metadata was read. */
const annotate = (into, src, alt) => (event) => {
  const { image, details } = event.detail.metadata;
  const shown = details.annotations?.length > 0;
  if (shown) into.replaceChildren(element("ui-annotated"));
  if (shown) into.firstElementChild.show({ src, alt, width: image.width, height: image.height, annotations: details.annotations });
};
const reader = (attributes = {}) => Object.assign(element("ui-artifact", attributes), { schemas });

function card(record) {
  const picture = byRecord(record);
  return element("article", {}, shot(picture),
    element("h2", {}, element("a", { href: `#/record/${record.id}` }, picture.title)), versions(picture));
}

function article(record) {
  const picture = byRecord(record);
  const series = pictures.filter((other) => other.subject === picture.subject);
  const view = element("div", { class: "view" }, shot(picture));
  const made = element("article", {}, element("h1", { tabindex: "-1" }, picture.title),
    element("p", { class: "ui-lead" }, "A made-up screen. It shows no real program."), view, versions(picture),
    element("p", {}, element("a", { href: FOLDER + picture.file, download: picture.file }, `Download ${picture.file} (${Math.ceil(picture.bytes / 1024)} KiB)`)));
  if (picture.annotations.length) {
    made.append(element("p", {}, "The marks are data inside the file; the pixels are unmarked. Dimming hides nothing: it is not a way to protect private data."));
  }
  if (series.length > 1) {
    made.append(element("section", { id: "section-series" }, element("h2", {}, "Side by side"),
      element("div", { class: "series" }, ...series.map((other) => element("figure", {}, shot(other), element("figcaption", {},
        other === picture ? element("strong", {}, `${other.subjectVersion} (this one)`) : element("a", { href: `#/record/${idOf(other)}` }, other.subjectVersion)))))));
  }
  const metadata = reader({ src: FOLDER + picture.file });
  metadata.addEventListener("ui-artifact", annotate(view, FOLDER + picture.file, `Made-up screen: ${picture.title}`));
  made.append(element("section", { id: "section-metadata" }, element("h2", {}, "Metadata, read from the picture"),
    element("p", {}, "Your browser has just opened the PNG, read its metadata and calculated the checksum of its pixels again."),
    metadata),
  element("section", { id: "section-format" }, element("h2", {}, "The format is a proposal"),
    element("p", {}, "The draft 0.1.0 ties a screenshot to a capture document and has no field for the version of the pictured thing. This proposal, 0.1.1-draft, names that version, the layout, theme, language and size, the picture it replaces, and marks to lay over it; the capture document is optional. Neither is approved."),
    element("p", {}, element("a", { href: `${FOLDER}artifact-metadata-0.1.1-draft.schema.json` }, "Schema of the proposal"), " · ", element("a", { href: `${FOLDER}index.json` }, "List of all pictures"))));
  return made;
}

startExplorer({
  noun: ["screenshot", "screenshots"], card, article,
  filters: { subjectVersion: "Version of the pictured thing", formatVersion: "Version of the metadata format", theme: "Theme", layout: "Layout" },
  records: async () => {
    const { list, schema } = await ready;
    pictures = list.pictures;
    schemas = { [list.format.version]: schema };
    return pictures.map((picture) => ({
      id: idOf(picture), title: picture.title, summary: picture.subject, category: picture.subject, sections: [],
      properties: { subjectVersion: picture.subjectVersion, formatVersion: picture.formatVersion, theme: picture.theme, layout: picture.layout, language: picture.language },
    }));
  },
});

// A picture of the visitor: chosen, or dropped anywhere on the page.
const dialog = document.getElementById("own-dialog");
const file = document.getElementById("own-file");
const shown = document.getElementById("own-picture");
async function open(chosen) {
  await ready.catch(() => {});
  const metadata = document.getElementById("own-metadata");
  const marks = document.getElementById("own-marks");
  marks.replaceChildren();
  URL.revokeObjectURL(shown.src);
  shown.hidden = false;
  shown.src = URL.createObjectURL(chosen);
  metadata.schemas = schemas;
  metadata.addEventListener("ui-artifact", (event) => {
    annotate(marks, shown.src, "Your picture with its marks")(event);
    shown.hidden = marks.childElementCount > 0;
  }, { once: true });
  if (!dialog.open) dialog.showModal();
  await metadata.show(chosen);
  document.querySelector("ui-console").write(metadata.dataset.state === "match" ? "info" : "warning", `${chosen.name}: ${metadata.firstElementChild.textContent.trim().slice(0, 90)}`);
}
shown.addEventListener("error", () => { shown.hidden = true; });
document.getElementById("own-open").addEventListener("click", () => file.click());
file.addEventListener("change", () => { if (file.files[0]) void open(file.files[0]); file.value = ""; });
document.addEventListener("dragover", (event) => { event.preventDefault(); document.body.classList.add("dropping"); });
document.addEventListener("dragleave", (event) => { if (!event.relatedTarget) document.body.classList.remove("dropping"); });
document.addEventListener("drop", (event) => {
  event.preventDefault();
  document.body.classList.remove("dropping");
  if (event.dataTransfer.files[0]) void open(event.dataTransfer.files[0]);
});
