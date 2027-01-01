// Starts the styleguide. The frame, the navigation, the search and the code viewer are patterns of web-assets.
import { startDocumentation } from "ui";
import { groups, moved } from "./site.js";
import "./window-frame.js";
import "./editor-frame.js";

performance.setResourceTimingBufferSize(3000); // checks.js looks up where the files came from
startDocumentation({ site: "cprima styleguide", groups, moved, attributes: "attributes.json" });
