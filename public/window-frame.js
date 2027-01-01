// <window-frame src="patterns/studio-panel.html" title="..." width="420" choices='{"scheme": ["light", "dark"]}'>
// shows a page in a frame whose width can be chosen, or pulled at its lower right corner. For this website only: it stands
// in for the window of another program. Each choice becomes a part of the address, ?scheme=dark.
const WIDTHS = [300, 420, 700];

customElements.define("window-frame", class extends HTMLElement {
  connectedCallback() {
    if (this.firstElementChild) return;
    const title = this.getAttribute("title") ?? "";
    this.removeAttribute("title"); // the frame has it; here it would be a tooltip over everything
    const bar = Object.assign(document.createElement("div"), { className: "ui-view-bar" });
    const frame = Object.assign(document.createElement("iframe"), { title, loading: "lazy" });
    const box = document.createElement("div");
    box.append(frame);
    const picked = JSON.parse(this.getAttribute("given") ?? "{}");
    const select = (name, values, value, change) => {
      const label = Object.assign(document.createElement("label"), { className: "ui-field" });
      const list = document.createElement("select");
      list.append(...values.map((one) => new Option(one, one.replace?.(/ pixels$/, "") ?? one)));
      list.value = value;
      list.addEventListener("change", () => change(list.value));
      label.append(Object.assign(document.createElement("span"), { textContent: name }), list);
      bar.append(label);
      return list;
    };
    const go = () => { frame.src = `${this.getAttribute("src")}?${new URLSearchParams(picked)}`; };
    select("Width", WIDTHS.map((width) => `${width} pixels`), this.getAttribute("width") ?? "420", (width) => { box.style.width = `${width}px`; });
    for (const [name, values] of Object.entries(JSON.parse(this.getAttribute("choices") ?? "{}"))) {
      picked[name] ??= values[0];
      select(name[0].toUpperCase() + name.slice(1), values, picked[name], (value) => { picked[name] = value; go(); });
    }
    box.style.width = `${this.getAttribute("width") ?? 420}px`;
    box.style.height = `${this.getAttribute("height") ?? 520}px`;
    go();
    this.append(bar, box);
  }
});
