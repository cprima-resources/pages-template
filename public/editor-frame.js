// <editor-frame src="patterns/sidebar-tree.html" place="side" title="..."> shows a view in a plain drawing of an editor window.
// "without-state" leaves out the choice of the state. For this website only. The place, the width, the height, the theme and the state can be chosen; the place changes nothing in the
// view but its size, as in the editor, where a reader may drag a view from the side bar to the panel.
const PLACES = { side: ["Side bar", 300, 480], panel: ["Bottom panel", 700, 250], editor: ["Editor", 700, 480] };
const CHOICES = {
  width: ["Width", [170, 300, 400, 700, 1000]], height: ["Height", [77, 150, 250, 480]],
  host: ["Theme", ["light", "dark", "contrast"]], state: ["State", ["filled", "loading", "empty", "error"]],
};

customElements.define("editor-frame", class extends HTMLElement {
  connectedCallback() {
    if (this.firstElementChild) return;
    const title = this.getAttribute("title") ?? "";
    this.removeAttribute("title"); // the frame has it; here it would be a tooltip over everything
    const made = (name, properties = {}, ...content) => { const one = Object.assign(document.createElement(name), properties); one.append(...content); return one; };
    const now = { place: this.getAttribute("place") ?? "side", host: document.documentElement.classList.contains("wa-dark") ? "dark" : "light", state: "filled" };
    [, now.width, now.height] = PLACES[now.place];
    const view = made("iframe", { title, loading: "lazy" });
    const alone = made("a", { textContent: "Open the layout alone" });
    const part = (name, words) => made("div", { className: `editor-part editor-part-${name}` }, words);
    const window_ = made("div", { className: "editor-window", tabIndex: 0 }, part("bar", ""), part("side", "Side bar"), part("editor", "Editor"), part("panel", "Panel"), view, made("div", { className: "editor-loading", role: "status", ariaLabel: "Loading" }));
    view.addEventListener("load", () => delete window_.dataset.loading);
    window_.setAttribute("role", "region");
    window_.setAttribute("aria-label", `${title}, can be moved sideways`);
    const address = () => `${this.getAttribute("src")}?${new URLSearchParams({ host: now.host, state: now.state })}`;
    const lists = {};
    const show = (reload) => {
      window_.dataset.place = now.place;
      window_.style.setProperty("--view-width", `${now.width}px`);
      window_.style.setProperty("--view-height", `${now.height}px`);
      for (const [name, list] of Object.entries(lists)) list.value = String(now[name]);
      alone.href = address();
      if (reload) { window_.dataset.loading = ""; view.src = address(); } // the view keeps its state in the meantime, as it has to in the editor
      else if (view.contentDocument?.documentElement) view.contentDocument.documentElement.dataset.host = now.host;
    };
    const bar = made("div", { className: "ui-view-bar" });
    const list = (name, label, options) => {
      lists[name] = made("select", {}, ...options.map(([value, words]) => new Option(words, value)));
      lists[name].addEventListener("change", ({ target }) => {
        now[name] = /^\d+$/.test(target.value) ? Number(target.value) : target.value;
        if (name === "place") [, now.width, now.height] = PLACES[now.place];
        show(name === "state");
      });
      bar.append(made("label", { className: "ui-field" }, made("span", { textContent: label }), lists[name]));
    };
    list("place", "Place", Object.entries(PLACES).map(([id, [words]]) => [id, words]));
    for (const [name, [label, values]] of Object.entries(CHOICES)) if (name !== "state" || !this.hasAttribute("without-state")) list(name, label, values.map((value) => [String(value), typeof value === "number" ? `${value} pixels` : value]));
    show(true);
    this.append(bar, window_, made("p", {}, alone));
  }
});
