// Stands in for the program behind a view in VS Code. Do not ship this file with an extension; what it does is done there by
// vscode.postMessage (ask for the data), vscode.setState and vscode.getState (keep the state while the view is hidden).
//   ?host= light, dark, contrast     ?state= filled, loading, empty, error
export async function host(view, name, source, nothing) {
  const wanted = new URLSearchParams(location.search);
  document.documentElement.dataset.host = ["light", "dark", "contrast"].includes(wanted.get("host")) ? wanted.get("host") : "light";
  const key = `editor-state ${name}`;
  const fill = async () => {
    try {
      const answer = await fetch(source);
      if (!answer.ok) throw new Error(`${source} was not found (${answer.status})`);
      const data = await answer.json();
      if (wanted.get("state") !== "empty") { view.data = data; return; }
      const none = nothing(data);
      if (none) view.data = none;
    } catch (error) { view.fail(error.message); }
  };
  try { view.state = JSON.parse(sessionStorage.getItem(key)); } catch { /* the browser keeps nothing; then it begins anew */ }
  view.addEventListener("editor-state", ({ detail }) => { try { sessionStorage.setItem(key, JSON.stringify(detail.state)); } catch { /* see above */ } });
  view.addEventListener("editor-action", ({ detail }) => { if (["retry", "again", "choose"].includes(detail.action)) { wanted.delete("state"); void fill(); } });
  if (wanted.get("state") === "error") view.fail("The program could not be read: Order.flow is locked by another program.");
  else if (wanted.get("state") !== "loading") await fill();
  document.documentElement.dataset.ready = "";
}
