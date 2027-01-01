// The one place that says where web-assets is, and in which versions. Every page loads this file first in its head:
// it writes the lines that load themes, icons, components and patterns. It also says what stands in the header of every page.
// On localhost the working copy of web-assets is used, so that a new version can be tried before it is published.
(() => {
  const PUBLISHED = "https://assets.cprima.net";
  const LOCAL = "http://localhost:8766";
  const versions = { theme: "0.1.0", fonts: "0.1.0-alpha.1", ui: "0.1.0-alpha.1", webawesome: "3.16.0", fontawesome: "7.3.1", reveal: "6.0.2" };
  const address = ["localhost", "127.0.0.1"].includes(location.hostname) ? LOCAL : PUBLISHED;
  const at = Object.fromEntries(Object.entries(versions).map(([name, version]) => [name, `${address}/${name}/${version}`]));
  window.assets = { address, versions, at };
  window.site = {
    root: new URL(".", document.currentScript.src).href, name: "cprima styleguide", home: "index.html",
    links: { Home: "index.html", Brand: "index.html#/brand-guide", Slides: "patterns/presentation.html", Screenshots: "screenshots.html" },
    band: { icon: "flask", text: "Alpha version.", link: "Report something", href: "https://github.com/cprima-resources/pages-template/issues" },
    search: "site.js",
    footer: "footer.json", // what the footer of this website has different from the one of all websites
  };
  // A panel inside another program loads its own stylesheet and script, and nothing of the websites.
  const only = document.currentScript.dataset.only;
  if (only) {
    document.write(only.split(" ").map((name) => `<link rel="stylesheet" href="${at.ui}/${name}.css" crossorigin="anonymous"><script type="module" src="${at.ui}/${name}.js"></script>`).join(""));
    return;
  }
  const style = (href) => `<link rel="stylesheet" href="${href}" crossorigin="anonymous">`;
  document.write(`
    <script src="${at.theme}/theme.js"></script>
    <script src="${at.ui}/width.js"></script>
    <script src="${at.ui}/header.js"></script>
    ${["LinLibertine", "LinBiolinum"].map((face) => `<link rel="preload" as="font" type="font/woff2" href="${at.fonts}/${face}.woff2" crossorigin="anonymous">`).join("")}
    ${style(`${at.webawesome}/styles/webawesome.css`)}
    ${style(`${at.fontawesome}/css/all.min.css`)}
    ${style(`${at.theme}/theme.css`)}
    ${style(`${at.theme}/fontawesome.css`)}
    ${style(`${at.theme}/webawesome.css`)}
    ${style(`${at.ui}/ui.css`)}
    <script type="importmap">{ "imports": { "ui": "${at.ui}/ui.js" } }</script>
    <script type="module" src="${at.ui}/ui.js"></script>`);
})();
