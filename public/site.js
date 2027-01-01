// The navigation. Every entry of "pages" is the title of a page, and everything else follows from it: the address is the title
// in small letters with hyphens, "Price tiers" stands at "#/price-tiers"; the content is <page-content id="price-tiers"> of the
// file; the text for language models is text/price-tiers.md; a pattern of web-assets has the same id in patterns.json.
// To add a page, add its title here and that part there. To rename one, do the same and add the old name to "moved" below.
// The brand comes first. The single components are a reference and stand last, folded, "under" one heading.
export const groups = [
  {
    title: "Start", file: "content/pages.html", icon: "house", plain: true,
    pages: ["Start", "Checks"],
  },
  {
    title: "Brand", file: "content/brand.html", pieces: true, icon: "stamp",
    text: "Colours by their Solarized names, typefaces, and what belongs to every website.",
    pages: ["Brand guide", "solarized-orange", "Colours", "Typography", "Domains", "Spacing", "Icon set", "Themes"],
  },
  {
    title: "Layouts", file: "content/layouts.html", pieces: true, icon: "table-columns",
    text: "Whole pages by name, and how wide they are.",
    pages: ["All layouts", "Application shell", "Header", "Width switcher"],
    links: {
      "Web page": "patterns/webpage.html", "Minimal page": "patterns/minimal.html", "Documentation": "patterns/documentation.html",
      "API reference": "patterns/api-reference.html", "Package registry": "patterns/package-registry.html", "Repository": "patterns/repository.html",
      "Learning": "patterns/learning.html", "Lesson with questions": "patterns/lesson-with-questions.html", "Explorer": "patterns/explorer.html", "Workbench": "patterns/workbench.html",
    },
  },
  {
    title: "Landing pages", file: "content/landing.html", icon: "plane-arrival", under: "Layouts", pieces: true,
    text: "Eight pages that say what something is and lead to one action.",
    pages: ["Choosing a landing page"],
    links: {
      "Project page": "patterns/landing-project.html", "Tool page": "patterns/landing-tool.html", "Concept page": "patterns/landing-concept.html",
      "Presentation page": "patterns/landing-presentation.html", "Resource page": "patterns/landing-resource.html", "Event page": "patterns/landing-event.html",
      "Product page": "patterns/landing-product.html", "Profile page": "patterns/landing-profile.html",
    },
  },
  {
    title: "For VS Code extensions", file: "content/vscode.html", icon: "code", under: "Layouts", pieces: true, closed: false,
    text: "Views for the side bar, the panel and the editor.",
    pages: ["Sidebar tree", "Sidebar list", "Panel table", "Editor report", "View in VS Code"],
  },
  {
    title: "Patterns of the brand", file: "content/brand-patterns.html", pieces: true, icon: "shapes",
    text: "What the websites of the brand have in common: bands, lines, articles, sources.",
    pages: [
      "Opening block", "Statement and lines", "Band for the state", "Long article", "Sources and terms",
      "Example to download", "Footer", "Footer: technical", "Footer: extended", "Footer: minimal", "Footer: attribution",
      "Gallery",
    ],
  },
  {
    title: "Patterns for tools", file: "content/patterns.html", icon: "screwdriver-wrench", closed: true,
    text: "Finding, filtering, and saying what goes on.",
    pages: [
      "Navigation tree", "Search", "Filter checkboxes", "Table of contents", "Breadcrumb trail", "Code viewer",
      "Resizable panels", "Command palette", "Toolbar", "Status bar", "Console", "Notifications",
      "Loading and error states", "Own files or kit",
    ],
  },
  {
    title: "Articles", file: "content/articles.html", icon: "newspaper",
    text: "A newspaper of filler text: front page, sections, articles.",
    pages: ["Newspaper articles"],
    links: {
      "Front page": "patterns/newspaper.html", "Section: Opinion": "patterns/newspaper.html#/section/opinion",
      "Lead story": "patterns/newspaper.html#/article/lead", "Long read": "patterns/newspaper.html#/article/long-read",
      "Article with charts": "patterns/newspaper.html#/article/figures",
    },
  },
  {
    title: "Data and engineering", file: "content/engineering.html", pieces: true, icon: "database",
    pages: [
      "From source to view", "Filter expression", "Dictionary", "Package catalogue", "Dependency graph", "Git graph",
      "Entries of a tracker", "Code explorer", "File changes", "Step by step", "Process diagram", "Decision table", "Assessment",
    ],
  },
  {
    title: "Panels in other programs", file: "content/panels.html", pieces: true, icon: "window-maximize",
    text: "What an extension inside another program looks like.",
    pages: ["Native windows", "Panel in UiPath Studio"],
    links: { "Panel alone": "patterns/studio-panel.html" },
  },
  {
    title: "Visual journalism", file: "content/visualizations.html", pieces: true, icon: "chart-column",
    pages: [
      "All visualizations", "Photograph", "Photo essay", "Infographic", "Statistical chart", "Data table", "Event timeline",
      "Fact box", "Pull quote", "Diagram", "Stacked bars", "Scorecard", "Ranked table", "Process", "Layers",
      "Incident timeline", "Checklist", "Generated picture",
    ],
  },
  {
    title: "Engineering records", file: "content/records.html", pieces: true, icon: "book-atlas",
    text: "Descent, maps, courses, tests and talks of technical things.",
    pages: ["Genealogy", "Topology map", "Market report", "Certificate", "Transcript"],
    links: { "Investigation": "patterns/investigation.html" },
  },
  {
    title: "Words", file: "content/cloud.html", pieces: true, icon: "cloud",
    pages: ["Word cloud"],
  },
  {
    title: "Classifieds and advertising", file: "content/classifieds.html", pieces: true, icon: "rectangle-ad",
    pages: [
      "Classified listing", "Classified group", "Display advertisement", "Public notice", "Directory",
      "House advertisement",
    ],
  },
  {
    title: "Games and entertainment", file: "content/games.html", pieces: true, icon: "puzzle-piece",
    pages: ["Crossword", "Crossword solution", "Sudoku", "Word search", "Comic strip", "Cartoon", "Quiz", "Horoscope"],
  },
  {
    title: "Slides", file: "content/slides.html", icon: "person-chalkboard",
    text: "A deck in the look of the brand, with notes and printing.",
    pages: ["Slide deck", "Definition slide"],
    links: { "Example deck": "patterns/presentation.html", "CI/CD": "patterns/ci-cd.html" },
  },
  {
    title: "Screenshots", file: "content/screenshots.html", icon: "camera",
    text: "Pictures that say themselves what they show, and in which version.",
    pages: ["Picture metadata", "Picture with marks"],
    links: { "All screenshots": "screenshots.html" },
  },
  {
    title: "Sales", file: "content/marketing.html", icon: "tags",
    text: "Present something and say what it costs, without tricks.",
    pages: [
      "Price tiers", "Feature comparison", "Hero", "Feature grid", "Customer quote", "Logo row", "Questions and answers",
      "Call-to-action band", "Announcement bar",
    ],
    links: {
      "Landing page of a product": "patterns/landing-product.html", "Landing page of a tool": "patterns/landing-project.html", "Landing page of a course": "patterns/landing-event.html",
      "Example: prices": "patterns/pricing.html",
    },
  },
  {
    title: "Overview", file: "content/components.html", icon: "list", under: "Single components", plain: true, closed: false,
    pages: ["All components", "Example screen"],
  },
  {
    title: "Native elements", file: "content/native.html", icon: "code", under: "Single components",
    text: "What the browser brings along. It looks right without a class.",
    pages: [
      "Buttons and links", "Form fields", "Choices", "Tables", "Lists", "Code", "Quotes", "Details and dialog", "Figures",
      "Progress and meter",
    ],
  },
  {
    title: "Actions", file: "content/actions.html", icon: "hand-pointer", under: "Single components",
    text: "Things people press.",
    pages: ["Button", "Button group", "Dropdown", "Copy button"],
  },
  {
    title: "Forms", file: "content/forms.html", icon: "pen-to-square", under: "Single components",
    text: "Fields for text, numbers, dates and choices. All of them take part in an ordinary form.",
    pages: [
      "Input", "Number input", "Textarea", "Select", "Checkbox", "Checkbox group", "Radio group", "Switch", "Slider",
      "Rating", "Colour picker", "Known date", "Time input", "One-time code", "Tag input",
    ],
  },
  {
    title: "Feedback", file: "content/feedback.html", icon: "bell", under: "Single components",
    text: "Tell people what is going on.",
    pages: ["Badge", "Tag", "Callout", "Toast", "Tooltip", "Spinner", "Progress bar", "Progress ring", "Skeleton"],
  },
  {
    title: "Navigation", file: "content/navigation.html", icon: "compass", under: "Single components",
    text: "Show where people are and where they can go.",
    pages: ["Breadcrumb", "Pagination", "Tab group", "Stepper", "Tree"],
  },
  {
    title: "Arrangement", file: "content/layout.html", icon: "layer-group", under: "Single components",
    text: "Arrange content, fold it away, or put it on top.",
    pages: ["Card", "Details", "Accordion", "Dialog", "Drawer", "Popover", "Divider", "Split panel", "Scroller", "Page"],
  },
  {
    title: "Images and media", file: "content/media.html", icon: "image", under: "Single components",
    text: "Icons, pictures and embedded pages.",
    pages: ["Icon", "Avatar", "Carousel", "Lightbox", "Comparison", "Animated image", "Zoomable frame", "QR code"],
  },
  {
    title: "Text and data", file: "content/data.html", icon: "chart-simple", under: "Single components",
    text: "Write numbers, dates and longer content the way the reader expects.",
    pages: [
      "Timeline", "Format number", "Format date", "Format bytes", "Relative time", "Counter", "Number ticker",
      "Code highlighter", "Markdown", "Include", "Random content",
    ],
  },
  {
    title: "Effects and helpers", file: "content/effects.html", icon: "wand-magic-sparkles", under: "Single components",
    text: "Movement, and building blocks that watch other elements.",
    pages: ["Animation", "Ambiance", "Popup", "Intersection observer", "Mutation observer", "Resize observer"],
  },
];

/** The name of a page in an address. */
export const slug = (title) => title.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");

export const pages = groups.flatMap((group) => group.pages.map((title) => ({ id: slug(title), title, group })));

// Names that pages had before. Such an address leads to the page under its present name.
export const moved = {
  "brand": "brand-guide", "brand-domains": "domains", "icons": "icon-set", "layouts": "all-layouts",
  "pattern-shell": "application-shell", "pattern-header": "header", "pattern-width": "width-switcher",
  "brand-opening": "opening-block", "brand-statement": "statement-and-lines", "brand-band": "band-for-the-state",
  "brand-article": "long-article", "brand-sources": "sources-and-terms", "brand-solution": "example-to-download",
  "pattern-gallery": "gallery", "pattern-tree": "navigation-tree", "pattern-search": "search",
  "pattern-filters": "filter-checkboxes", "pattern-toc": "table-of-contents", "pattern-breadcrumbs": "breadcrumb-trail",
  "pattern-code": "code-viewer", "pattern-split": "resizable-panels", "pattern-palette": "command-palette",
  "pattern-toolbar": "toolbar", "pattern-status": "status-bar", "pattern-console": "console",
  "pattern-notify": "notifications", "pattern-states": "loading-and-error-states",
  "pattern-sources": "own-files-or-kit", "articles": "newspaper-articles", "data-contracts": "from-source-to-view",
  "filter": "filter-expression", "view-dictionary": "dictionary", "view-catalog": "package-catalogue",
  "view-graph": "dependency-graph", "view-tracker": "entries-of-a-tracker", "view-code": "code-explorer",
  "view-comparison": "file-changes", "view-trace": "step-by-step", "view-assessment": "assessment",
  "panel-studio": "panel-in-uipath-studio", "panel-editor": "view-in-vs-code", "visualizations": "all-visualizations",
  "chart-bars": "stacked-bars", "chart-scores": "scorecard", "chart-rank": "ranked-table", "chart-process": "process",
  "chart-strata": "layers", "chart-incident": "incident-timeline", "art": "generated-picture",
  "pattern-slides": "slide-deck", "pattern-artifact": "picture-metadata", "pattern-annotated": "picture-with-marks",
  "pattern-prices": "price-tiers", "pattern-compare": "feature-comparison", "pattern-hero": "hero",
  "pattern-features": "feature-grid", "pattern-quote": "customer-quote", "pattern-logos": "logo-row",
  "pattern-questions": "questions-and-answers", "pattern-band": "call-to-action-band",
  "pattern-announcement": "announcement-bar", "elements": "all-components", "example": "example-screen",
  "native-buttons": "buttons-and-links", "native-fields": "form-fields", "native-choices": "choices",
  "native-tables": "tables", "native-lists": "lists", "native-code": "code", "native-quotes": "quotes",
  "native-details": "details-and-dialog", "native-figures": "figures", "native-progress": "progress-and-meter",
  "color-picker": "colour-picker", "otp-input": "one-time-code", "filters": "filter-checkboxes",
};

// What the search of every page finds: the pages, and the links in the navigation.
const address = (path) => new URL(path, import.meta.url).href;
export const commands = [
  ...pages.map(({ id, title, group }) => ({ title, group: group.title, href: address(`index.html#/${id}`) })),
  ...groups.flatMap((group) => Object.entries(group.links ?? {}).map(([title, path]) => ({ title, group: group.title, href: address(path) }))),
];
