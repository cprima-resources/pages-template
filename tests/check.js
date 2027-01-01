// Helpers of check.py. They run inside the tested page and return lists of problems.
(() => {
  const wait = (time) => new Promise((done) => setTimeout(done, time));
  const inside = (root) => [...root.querySelectorAll("*")].flatMap((element) =>
    [element, ...(element.shadowRoot ? inside(element.shadowRoot) : [])]);
  const name = (element) => `<${element.localName}${element.id ? ` id="${element.id}"` : ""}${typeof element.className === "string" && element.className ? ` class="${element.className}"` : ""}>`;

  // Waits until the components have drawn themselves and the pictures are there.
  window.settled = async () => {
    for (let round = 0; round < 3; round++) {
      await Promise.all(inside(document.body).map((element) => element.updateComplete));
      await wait(20);
    }
    // A picture far down the page is only fetched when somebody scrolls there; here it has to come now.
    for (const image of document.images) if (image.loading === "lazy") image.loading = "eager";
    await Promise.race([wait(5000),Promise.all([...document.images].map((image) => image.complete || new Promise((done) => {
      image.addEventListener("load", done); image.addEventListener("error", done);
    })))]);
  };

  // ------------------------------------------------ contrast
  const pen = new OffscreenCanvas(1, 1).getContext("2d", { willReadFrequently: true });
  const known = new Map();
  function colour(text) { // [red, green, blue, opacity], whatever notation the browser uses
    if (!known.has(text)) {
      pen.clearRect(0, 0, 1, 1);
      pen.fillStyle = text;
      pen.fillRect(0, 0, 1, 1);
      const [r, g, b, a] = pen.getImageData(0, 0, 1, 1).data;
      known.set(text, [r, g, b, a / 255]);
    }
    return known.get(text);
  }
  const above = (element) => element.assignedSlot ?? element.parentElement ?? element.getRootNode().host ?? null;
  const mix = (top, under) => [0, 1, 2].map((i) => top[i] * top[3] + under[i] * (1 - top[3])).concat(1);
  const light = (c) => {
    const [r, g, b] = c.slice(0, 3).map((v) => (v /= 255) <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4);
    return .2126 * r + .7152 * g + .0722 * b;
  };

  function contrastProblems() {
    const found = new Set();
    for (const element of inside(document.body)) {
      const text = [...element.childNodes].filter((node) => node.nodeType === 3).map((node) => node.data).join("").trim();
      if (!text || ["script", "style", "option", "progress", "meter"].includes(element.localName)) continue;
      const box = element.getBoundingClientRect();
      const style = getComputedStyle(element);
      if (box.width < 2 || box.height < 2 || !element.checkVisibility({ visibilityProperty: true, opacityProperty: true })) continue;
      const layers = [];
      let skip = style.clip !== "auto" || style.clipPath !== "none";
      for (let at = element; at && !skip; at = above(at)) {
        const own = getComputedStyle(at);
        if (at.hasAttribute("disabled") || at.disabled || at.ariaDisabled === "true" || Number(own.opacity) < 1 || at.dataset.theme && at.localName !== "html") skip = true;
        if (own.backgroundImage !== "none") skip = true;
        const back = colour(own.backgroundColor);
        if (back[3] > 0) layers.push(back);
        if (back[3] === 1) break;
      }
      if (skip) continue;
      const ground = layers.reverse().reduce((under, top) => mix(top, under), [255, 255, 255, 1]);
      const front = mix(colour(style.color), ground);
      const [high, low] = [light(front), light(ground)].sort((a, b) => b - a);
      const ratio = (high + .05) / (low + .05);
      const large = parseFloat(style.fontSize) >= 24 || (parseFloat(style.fontSize) >= 18.66 && Number(style.fontWeight) >= 700);
      if (ratio < (large ? 3 : 4.5)) {
        const host = element.getRootNode().host;
        found.add(`contrast ${ratio.toFixed(2)}: "${text.slice(0, 30)}" in ${host ? `${name(host)} ` : ""}${name(element)}`);
      }
    }
    return [...found];
  }

  // ------------------------------------------------ what check.py calls
  window.contrastProblems = contrastProblems;
  window.navigationProblems = async () => {
    const { groups, slug } = await import(new URL("site.js", document.baseURI));
    const { elements } = await (await fetch("attributes.json")).json();
    const found = [];
    const shown = new Set();
    const pages = new Map(); // address: title
    const plainly = (title) => title.toLowerCase().replace(/[^a-z0-9]|s\b/g, ""); // "Icon" and "Icons" would be taken for each other
    for (const group of groups) {
      const text = await (await fetch(group.file)).text();
      const parts = [...text.matchAll(/<page-content id="([^"]+)"([^>]*)>/g)];
      const ids = parts.map((part) => part[1]);
      for (const title of group.pages) {
        const id = slug(title);
        const like = [...pages.values()].find((other) => plainly(other) === plainly(title));
        if (like) found.push(`two pages are called "${title}" and "${like}"`);
        pages.set(id, title);
        if (!ids.includes(id)) found.push(`"${title}" is in the navigation, but ${group.file} has no part "${id}"`);
        if (group.plain || id === "brand-guide") continue; // these have no text file of their own
        const answer = await fetch(`text/${id}.md`);
        if (!answer.ok) found.push(`text/${id}.md is missing`);
        else if ((await answer.text()).split("\n")[0] !== `# ${title}`) found.push(`text/${id}.md is not called "${title}"`);
      }
      for (const id of ids) if (!group.pages.some((title) => slug(title) === id)) found.push(`${id} is in ${group.file} but not in the navigation`);
      for (const part of parts) {
        if (/ title=/.test(part[2])) found.push(`${part[1]} has a title of its own; it stands in site.js`);
        for (const tag of part[2].match(/tags="([^"]+)"/)?.[1].split(" ") ?? []) shown.add(tag);
      }
    }
    for (const tag of Object.keys(elements)) if (!shown.has(tag)) found.push(`${tag} has no page`);
    for (const tag of shown) if (!elements[tag]) found.push(`${tag} is not in attributes.json`);
    const { patterns } = await (await fetch(`${assets.at.ui}/patterns.json`)).json();
    for (const pattern of patterns) {
      if (pages.get(pattern.id) !== pattern.title) found.push(`the pattern ${pattern.id}, "${pattern.title}", has no page of this name and title`);
      for (const file of pattern.files) if (!(await fetch(`${assets.at.ui}/${file}`)).ok) found.push(`the pattern ${pattern.id} names ${file}, which is not there`);
    }
    return found;
  };

  const shared = () => {
    const found = fontProblems();
    for (const hidden of document.querySelectorAll('[hidden]:not([hidden="until-found"])')) {
      if (hidden.getClientRects().length && !hidden.closest(".reveal")) found.push(`hidden, but visible: <${hidden.localName} id="${hidden.id}">`);
    }
    if (document.querySelectorAll("h1").length !== 1) found.push(`${document.querySelectorAll("h1").length} main headings`);
    for (const part of document.querySelectorAll(":not(:defined)")) found.push(`never defined: ${name(part)}`);
    const ids = [...document.querySelectorAll("[id]")].map((part) => part.id);
    for (const twice of new Set(ids.filter((one, at) => ids.indexOf(one) !== at))) found.push(`id used twice: ${twice}`);
    for (const image of document.images) if (!image.naturalWidth) found.push(`empty picture: ${image.src}`);
    for (const link of document.querySelectorAll("a")) if (!link.textContent.trim() && !link.ariaLabel && !link.querySelector("[alt]")) found.push(`link without words: ${link.outerHTML.slice(0, 80)}`);
    return found.concat(contrastProblems());
  };

  // A page of its own, in the folder patterns.
  // The typefaces of the brand are loaded, and stand where brand.md says.
  const fontProblems = () => {
    const found = [];
    const wanted = { body: "Linux Libertine", "[data-region=main] h1, .reveal h1": "Linux Biolinum", "[data-region=main] code": "Noto Sans Mono", "[data-region=header]": "Linux Biolinum" };
    for (const [selector, face] of Object.entries(wanted)) {
      const part = document.querySelector(selector);
      if (!part) continue;
      if (!getComputedStyle(part).fontFamily.startsWith(`"${face}"`)) found.push(`${selector} is set in ${getComputedStyle(part).fontFamily.slice(0, 40)} instead of ${face}`);
      if (part.checkVisibility() && ![...document.fonts].some((entry) => entry.family.replaceAll('"', "") === face && entry.status === "loaded")) found.push(`${face} is not loaded`);
    }
    return found;
  };

  window.layoutProblems = async () => {
    const { checkLayout } = await import(`${assets.at.ui}/layouts.js`);
    return [...await checkLayout(), ...shared()];
  };

  window.pageProblems = async (id) => {
    const found = [];
    const main = document.getElementById("main");
    if (!main.querySelector(".ui-lead, .ui-title-block p")) found.push("no description");
    const current = [...document.querySelectorAll('[data-region="sidebar"] ui-tree a[aria-current="page"]')].map((entry) => entry.hash);
    if (current.length !== 1 || current[0] !== `#/${id}`) found.push(`wrong current entry: ${current}`);
    const plain = ["start", "all-components", "example-screen", "checks"].includes(id);
    if (!plain) {
      const examples = main.querySelectorAll(".ui-example").length;
      // A component is shown in several ways; a whole piece, such as a comic or a catalogue, may be shown once. A slide is an example, too.
      const { pages } = await import(new URL("site.js", document.baseURI).href);
      const least = pages.find((page) => page.id === id)?.group.pieces ? 1 : 2;
      if (examples + document.querySelectorAll("ui-frames .ui-frame").length < least && !["brand-guide", "all-layouts", "own-files-or-kit", "all-visualizations"].includes(id)) found.push(`${examples} examples`);
      for (const example of main.querySelectorAll(".ui-example")) if (!example.querySelector(":scope > ui-code pre")?.textContent) found.push("an example without its code");
      if (!main.querySelector(".ui-neighbours a")) found.push("no previous and next");
    }
    // An example may still read its data, on a slow computer; one that stays empty is a fault.
    const empty = () => [...main.querySelectorAll(".ui-demo")].some((demo) => !demo.innerText.trim() && !demo.querySelector("svg, img, canvas, iframe, input, hr, wa-icon") || demo.querySelector("ui-graph:empty"));
    for (let turn = 0; turn < 30 && empty(); turn++) await new Promise((done) => setTimeout(done, 100));
    for (const demo of main.querySelectorAll(".ui-demo")) {
      const title = demo.parentElement.querySelector("h2")?.textContent;
      const parts = inside(demo).filter((part) => {
        const box = part.getBoundingClientRect();
        return box.width >= 8 && box.height >= 2 && part.checkVisibility({ visibilityProperty: true, opacityProperty: true });
      });
      if (demo.getBoundingClientRect().height < 35 || !parts.length) found.push(`nothing to see in the example "${title}"`);
      for (const part of demo.querySelectorAll("wa-icon")) {
        if (part.checkVisibility() && !part.shadowRoot?.querySelector("svg")) found.push(`empty icon in "${title}": ${part.name}`);
      }
    }
    if (id === "checks") {
      for (let i = 0; i < 90 && !document.querySelector("#checks[data-result]"); i++) await wait(200);
      if (document.getElementById("checks").dataset.result !== "good") found.push(`checks: ${document.getElementById("checks").innerText}`);
    }
    return found.concat(shared());
  };

  // Text columns are whole on the screen; filler says that it is Latin; every chart is complete.
  window.newspaperProblems = () => {
    const found = [];
    const room = innerHeight - document.querySelector("header[data-region=header]").offsetHeight;
    for (const part of document.querySelectorAll(".ui-columns")) {
      const count = Number(part.dataset.columns);
      const box = part.getBoundingClientRect();
      if (count > 1 && box.height > room) found.push(`a column of ${Math.round(box.height)} pixels does not fit on the screen`);
      if (innerWidth < 500 && count > 1) found.push("several columns on a phone");
      if (part.scrollWidth > part.clientWidth + 1) found.push("text runs out of its columns");
      if (!part.textContent.trim()) found.push("empty columns");
    }
    for (const part of document.querySelectorAll(".ui-columns p, .ui-headline, .ui-kicker, .ui-deck, figcaption[lang]")) {
      if (part.closest("[lang]").lang !== "la") found.push(`filler without its language: ${part.textContent.slice(0, 20)}`);
    }
    for (const story of document.querySelectorAll(".ui-story")) if (story.textContent.trim().length < 60) found.push("a story without text");
    for (const art of document.querySelectorAll("ui-art")) if (!art.querySelector("svg path") || !art.ariaLabel && !art.getAttribute("aria-label")) found.push("a picture without lines or description");
    return found;
  };

  // Data a chart must refuse, and data it must take.
  window.chartCases = () => {
    const good = { title: "T", summary: "S", series: [{ id: "a", label: "A" }], rows: [{ label: "R", values: { a: 1 } }] };
    const row = (value) => ({ ...good, rows: [{ label: "R", values: { a: value } }] });
    const plot = (kind, values) => ({ title: "T", summary: "S", kind, x: { label: "X" }, y: { label: "Y" }, series: [{ label: "A", points: values.map((y, x) => ({ x, y })) }] });
    const events = (...dates) => ({ title: "T", summary: "S", contract: "timeline/1", events: dates.map((date, at) => ({ id: String(at), date, title: "E" })) });
    const diagram = ([a, b, c, d]) => ({ title: "T", summary: "S", parts: [{ id: "a", label: "A", col: a, row: b }, { id: "b", label: "B", col: c, row: d }], links: [{ from: "a", to: "b" }] });
    const quiz = (right) => ({ title: "T", summary: "S", contract: "assessment/1", pass: 1, questions: [{ id: "q", kind: "choice", points: 1, question: "Q", answers: ["A", "B"], right: [right], why: "W" }] });
    const cases = [
      ["ui-bars", good, "drawn"], ["ui-bars", row(0), "drawn"], ["ui-bars", row(null), "drawn"], ["ui-bars", row(9e15), "drawn"], ["ui-bars", row(.004), "drawn"],
      ["ui-bars", null, "wrong"], ["ui-bars", { ...good, title: "" }, "wrong"], ["ui-bars", { ...good, summary: undefined }, "wrong"], ["ui-bars", { ...good, rows: [] }, "wrong"],
      ["ui-bars", { ...good, rows: "x" }, "wrong"], ["ui-bars", row(-1), "wrong"], ["ui-bars", row(undefined), "wrong"], ["ui-bars", row("3"), "wrong"], ["ui-bars", row(Infinity), "wrong"],
      ["ui-bars", { ...good, rows: [{ label: "R", values: { a: 1, b: 2 } }] }, "wrong"], ["ui-bars", { ...good, series: Array.from({ length: 5 }, (_, at) => ({ id: `s${at}`, label: "x" })) }, "wrong"],
      ["ui-scores", { title: "T", summary: "S", scores: [{ value: 1, label: "L" }] }, "drawn"], ["ui-scores", { title: "T", summary: "S", scores: [{ value: 1 }] }, "wrong"],
      ["ui-rank", { title: "T", summary: "S", by: "a", columns: good.series, rows: good.rows }, "drawn"], ["ui-rank", { title: "T", summary: "S", by: "b", columns: good.series, rows: good.rows }, "wrong"],
      ["ui-genealogy", { title: "T", summary: "S", origin: { name: "A" } }, "drawn"], ["ui-genealogy", { title: "T", summary: "S", origin: { name: "A", children: [{}] } }, "wrong"],
      ["ui-topology", { title: "T", summary: "S", zones: [{ id: "z", label: "Z", nodes: [{ id: "a", label: "A" }, { id: "b", label: "B" }] }], links: [{ from: "a", to: "b", label: "L" }] }, "drawn"], ["ui-topology", { title: "T", summary: "S", zones: [{ id: "z", label: "Z", nodes: [{ id: "a", label: "A" }] }], links: [{ from: "a", to: "b", label: "L" }] }, "wrong"],
      ["ui-market", { title: "T", summary: "S", unit: "U", times: ["1", "2"], rows: [{ name: "A", values: [null, null] }] }, "drawn"], ["ui-market", { title: "T", summary: "S", unit: "U", times: ["1", "2"], rows: [{ name: "A", values: [1] }] }, "wrong"],
      ["ui-strata", { title: "T", summary: "S", layers: [{ label: "L", value: 0 }] }, "drawn"], ["ui-strata", { title: "T", summary: "S", layers: [{ label: "L", value: -2 }] }, "wrong"],
      ["ui-incident", { title: "T", summary: "S", events: [{ time: "10:00", title: "E" }] }, "drawn"], ["ui-incident", { title: "T", summary: "S", events: [{ time: "25:00", title: "E" }] }, "wrong"],
      ["ui-incident", { title: "T", summary: "S", events: [{ time: "10:00", title: "E" }, { time: "09:00", title: "F" }] }, "wrong"],
      ["ui-checklist", { title: "T", summary: "S", mode: "read-do", items: [{ action: "A" }] }, "drawn"], ["ui-checklist", { title: "T", summary: "S", mode: "read-do", items: [{ challenge: "A" }] }, "wrong"],
      ["ui-checklist", { title: "T", summary: "S", mode: "other", items: [{ action: "A" }] }, "wrong"],
      ["ui-plot", plot("line", [1, 2]), "drawn"], ["ui-plot", plot("line", [5]), "drawn"], ["ui-plot", plot("line", [1, null]), "drawn"], ["ui-plot", plot("scatter", [0, 0]), "drawn"], ["ui-plot", plot("line", [0, 9e15]), "drawn"],
      ["ui-plot", plot("pie", [1]), "wrong"], ["ui-plot", plot("line", [-1]), "wrong"], ["ui-plot", plot("bar", [1]), "wrong"], ["ui-plot", plot("scatter", [null]), "wrong"], ["ui-plot", { ...plot("line", [1]), y: {} }, "wrong"],
      ["ui-timeline", events("2026", "2027-01", "2027-01-05"), "drawn"], ["ui-timeline", events("2027-01-05", "2027-01"), "drawn"], ["ui-timeline", events("2027", "2026"), "drawn"], ["ui-timeline", events("2027", "2026", "2028"), "wrong"], ["ui-timeline", events("soon"), "wrong"],
      ["ui-diagram", diagram([0, 0, 1, 0]), "drawn"], ["ui-diagram", diagram([0, 0, 1, 1]), "wrong"], ["ui-diagram", diagram([0, 0, 0, 0]), "wrong"],
      ["ui-data-table", { title: "T", summary: "S", columns: [{ id: "a", label: "A" }], rows: [{ label: "R", values: { a: "x" } }] }, "drawn"], ["ui-data-table", { title: "T", summary: "S", columns: [{ id: "a", label: "A" }], rows: [{ label: "R", values: {} }] }, "wrong"],
      ["ui-classifieds", { title: "T", summary: "S", groups: [{ title: "G", items: [{ title: "A" }] }] }, "wrong"], ["ui-directory", { title: "T", summary: "S", entries: [{ name: "N", what: "W" }] }, "wrong"],
      ["ui-comic", { title: "T", summary: "S", frames: [{ alt: "A", figures: [{ shape: "circle" }] }] }, "drawn"], ["ui-comic", { title: "T", summary: "S", frames: [{ figures: [{ shape: "circle" }] }] }, "wrong"], ["ui-comic", { title: "T", summary: "S", frames: [{ alt: "A", figures: [{ shape: "toString" }] }] }, "wrong"],
      ["ui-quiz", quiz(0), "drawn"], ["ui-quiz", quiz(2), "wrong"], ["ui-horoscope", { title: "T", summary: "S", entries: [{ sign: "A", from: "a", to: "b", text: "t" }] }, "wrong"],
      ["ui-sudoku", { title: "T", summary: "S", puzzle: "123" }, "wrong"], ["ui-word-search", { title: "T", summary: "S", letters: ["CAT", "CAT"], words: ["CAT"] }, "wrong"],
      ["ui-process", { title: "T", summary: "S", steps: [{ id: "a", label: "A" }] }, "drawn"],
      ["ui-process", { title: "T", summary: "S", steps: [{ id: "a", label: "A" }], arrows: [{ from: "a", to: "b" }] }, "wrong"],
      ["ui-process", { title: "T", summary: "S", steps: [{ id: "a", label: "A" }, { id: "a", label: "B" }] }, "wrong"],
    ];
    const found = [];
    cases.forEach(([tag, data, wanted], at) => {
      const chart = document.createElement(tag);
      document.body.append(chart);
      chart.data = data;
      if (chart.dataset.state !== wanted) found.push(`case ${at + 1}, ${tag}: ${chart.dataset.state}, not ${wanted}`);
      if (wanted === "wrong" && !(chart.querySelector("[role=alert]")?.textContent.replace("This cannot be drawn. ", "").length > 10)) found.push(`case ${at + 1}, ${tag}: no message`);
      if (/NaN|undefined|Infinity/.test(chart.innerHTML) && wanted === "drawn") found.push(`case ${at + 1}, ${tag}: a wrong number in the picture`);
      chart.remove();
    });
    return found;
  };

  // The slide on screen: everything in it lies inside its frame.
  window.slideProblems = () => {
    const slide = deck.getCurrentSlide();
    const frame = slide.getBoundingClientRect();
    const found = [];
    if (frame.top < -1 || frame.left < -1 || frame.right > innerWidth + 1 || frame.bottom > innerHeight + 1) found.push("the slide is larger than the window");
    const outside = [...slide.querySelectorAll("*:not(aside, aside *)")].filter((part) => {
      const box = part.getBoundingClientRect();
      return box.width && part.checkVisibility() && !part.closest("pre code *") && (box.bottom > frame.bottom + 1 || box.right > frame.right + 1 || box.left < frame.left - 1 || box.top < frame.top - 1);
    });
    for (const part of outside.slice(0, 3)) found.push(`cut off: ${name(part)}`);
    for (const code of slide.querySelectorAll("pre code")) if (code.scrollWidth > code.clientWidth + 1 || code.scrollHeight > code.clientHeight + 1) found.push("the code is cut off");
    const size = parseFloat(getComputedStyle(slide).fontSize) * frame.width / slide.offsetWidth;
    if (size < 15) found.push(`the text is only ${size.toFixed(1)} pixels high`);
    return found.concat(contrastProblems());
  };

  // Files a reader must refuse, made from a good one, and how it shows text that looks like HTML.
  window.artifactProblems = async () => {
    const { readArtifact, UiArtifact } = await import(`${assets.at.ui}/artifact.js`);
    const folder = new URL("fixtures/screenshots/", document.baseURI);
    const good = new Uint8Array(await (await fetch(new URL("form-1.0.0.png", folder))).arrayBuffer());
    const schema = await (await fetch(new URL("artifact-metadata-0.1.1-draft.schema.json", folder))).json();
    const schemas = { "0.1.1-draft": schema };
    const crc = (data) => {
      let sum = -1;
      for (const byte of data) { sum ^= byte; for (let k = 0; k < 8; k++) sum = sum & 1 ? (sum >>> 1) ^ 0xedb88320 : sum >>> 1; }
      return (sum ^ -1) >>> 0;
    };
    const number = (value) => [value >>> 24, value >>> 16 & 255, value >>> 8 & 255, value & 255];
    const chunk = (text, packed = false) => {
      const content = new Uint8Array([..."iTXtartifact-metadata"].map((c) => c.charCodeAt(0)).concat(0, packed ? 1 : 0, 0, 0, 0));
      const body = new Uint8Array(content.length + text.length);
      body.set(content); body.set(text, content.length);
      return new Uint8Array([...number(body.length - 4), ...body, ...number(crc(body))]);
    };
    const start = 33; // after the signature and the first part
    const size = new DataView(good.buffer).getUint32(start);
    const old = good.subarray(start, start + 12 + size);
    const rest = good.subarray(start + 12 + size);
    const metadata = JSON.parse(new TextDecoder().decode(old.subarray(8 + 22, old.length - 4)));
    const file = (...parts) => new Blob([good.subarray(0, start), ...parts, rest], { type: "image/png" });
    const bytes = (value) => new TextEncoder().encode(typeof value === "string" ? value : JSON.stringify(value));
    const pack = async (data) => new Uint8Array(await new Response(new Blob([data]).stream().pipeThrough(new CompressionStream("deflate"))).arrayBuffer());
    const large = bytes(`${JSON.stringify(metadata).slice(0, -1)}${" ".repeat(1100000)}}`);
    const flipped = old.slice();
    flipped[flipped.length - 1] ^= 1;
    const inside = { x: 10, y: 10, width: 20, height: 20 };
    const marked = (...annotations) => ({ ...metadata, details: { ...metadata.details, annotations } });
    const old01 = { ...metadata, schemaVersion: "0.1.3", details: { captureId: "x" } };
    const cases = {
      "a good file": [file(old), "ok"],
      "packed metadata": [file(chunk(await pack(bytes(metadata)), true)), "ok"],
      "the draft 0.1": [file(chunk(bytes(old01))), "ok"],
      "no PNG": [new Blob(["text"]), "file"],
      "cut off": [new Blob([good.subarray(0, good.length - 500)]), "file"],
      "wrong checksum of a part": [file(flipped), "file"],
      "no metadata": [file(), "absent"],
      "metadata twice": [file(old, old), "duplicate"],
      "no JSON": [file(chunk(bytes("{broken"))), "json"],
      "no UTF-8": [file(chunk(new Uint8Array([123, 255, 125]))), "json"],
      "a newer version": [file(chunk(bytes({ ...metadata, schemaVersion: "0.3.0" }))), "version"],
      "a version named like a part of every object": [file(chunk(bytes({ ...metadata, schemaVersion: "constructor" }))), "version"],
      "a version as a number": [file(chunk(bytes({ ...metadata, schemaVersion: 0.2 }))), "version"],
      "an unknown field": [file(chunk(bytes({ ...metadata, more: 1 }))), "schema"],
      "a missing field": [file(chunk(bytes({ ...metadata, details: {} }))), "schema"],
      "an unknown kind of mark": [file(chunk(bytes(marked({ kind: "arrow", box: inside })))), "schema"],
      "a mark without a box": [file(chunk(bytes(marked({ kind: "rectangle" })))), "schema"],
      "a mark beyond the edge": [file(chunk(bytes(marked({ kind: "rectangle", box: { ...inside, x: metadata.image.width - 5 } })))), "schema"],
      "a hole beyond the edge": [file(chunk(bytes(marked({ kind: "dim", holes: [{ box: { ...inside, y: metadata.image.height } }] })))), "schema"],
      "two dimmings": [file(chunk(bytes(marked({ kind: "dim" }, { kind: "dim" })))), "schema"],
      "a dimming above 1": [file(chunk(bytes(marked({ kind: "dim", strength: 1.5 })))), "schema"],
      "a mark with a target": [file(chunk(bytes(marked({ kind: "highlight", box: inside, target: { elementId: "e1" } })))), "ok"],
      "too large": [file(chunk(large)), "size"],
      "too large when unpacked": [file(chunk(await pack(large), true)), "size"],
    };
    const found = [];
    for (const [what, [blob, wanted]] of Object.entries(cases)) {
      const got = await readArtifact(blob, { schemas }).then((result) => result.pixels.match ? "ok" : "changed", (error) => error.reason ?? String(error));
      if (got !== wanted) found.push(`${what}: expected ${wanted}, got ${got}`);
    }
    const changed = structuredClone(metadata);
    changed.image.pixelsSha256 = "0".repeat(64);
    changed.title = "<img src=x onerror=window.broken=1><b>bold</b>";
    const element = document.body.appendChild(new UiArtifact());
    element.schemas = schemas;
    await element.show(file(chunk(bytes(changed))));
    if (element.dataset.state !== "changed" || !element.textContent.includes("DO NOT match")) found.push("other pixels are not reported");
    if (element.querySelector("img, b") || window.broken || !element.textContent.includes("<b>bold</b>")) found.push("text from a file was read as HTML");
    element.remove();
    // The way a visitor does it: drop a file on the page.
    const data = new DataTransfer();
    data.items.add(new File([file(old)], "own.png", { type: "image/png" }));
    document.dispatchEvent(new DragEvent("drop", { dataTransfer: data, bubbles: true, cancelable: true }));
    for (let i = 0; i < 50 && !document.getElementById("own-metadata").dataset.state; i++) await wait(100);
    if (!document.getElementById("own-dialog").open || document.getElementById("own-metadata").dataset.state !== "match") found.push("a dropped picture is not read");
    document.getElementById("own-dialog").close();
    return found;
  };

  window.widthProblems = async () => {
    await new Promise((done) => requestAnimationFrame(() => setTimeout(done, 30)));
    const root = document.documentElement;
    const bar = document.querySelector('[data-region="header"]');
    const header = bar?.getBoundingClientRect();
    const cut = [...bar?.querySelectorAll(":scope > *, .ui-actions > *") ?? []].filter((part) => {
      const box = part.getBoundingClientRect();
      return box.width && (box.top < header.top || box.bottom > header.bottom + 1 || box.left < 0 || box.right > innerWidth);
    }).map((part) => `cut off in the header at ${innerWidth}: ${name(part)}`);
    if (root.scrollWidth <= innerWidth) return cut;
    const wide = [...document.querySelectorAll("body *")]
      .filter((part) => part.getBoundingClientRect().right > innerWidth + 1).slice(0, 4).map(name);
    return [...cut, `scrolls sideways at ${innerWidth}: ${root.scrollWidth} pixels, ${wide.join(" ")}`];
  };

  // Presses every button of the examples once; errors are noticed by check.py.
  window.pressEverything = async () => {
    const buttons = [...document.querySelectorAll(".ui-demo :is(button, wa-button, wa-switch)")]
      .filter((button) => !button.hasAttribute("href") && !button.disabled && button.checkVisibility());
    for (const button of buttons) {
      button.click();
      await wait(40);
    }
    await wait(300);
    for (const open of document.querySelectorAll("dialog[open]")) open.close();
    for (const open of document.querySelectorAll("wa-dialog, wa-drawer")) open.open = false;
    await wait(300);
    return [];
  };
})();
