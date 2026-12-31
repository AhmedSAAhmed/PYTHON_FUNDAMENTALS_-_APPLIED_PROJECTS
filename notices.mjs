import { readFileSync, readdirSync, existsSync, writeFileSync } from "node:fs";
const packages = JSON.parse(readFileSync("package-lock.json")).packages;
let text =
  "Ahmed Salama | Third-party notices\n\nPyodide 0.27.7 (MPL-2.0) unmodified runtime and corresponding source: https://github.com/pyodide/pyodide/tree/0.27.7\nPython license: https://docs.python.org/3/license.html\n";
for (let [path, pkg] of Object.entries(packages)) {
  if (!path || pkg.dev || !existsSync(path)) continue;
  text +=
    "\n\n" + path.slice(13) + " " + pkg.version + " " + pkg.license + "\n";
  for (let file of readdirSync(path))
    if (/^(licen[cs]e|notice|copying)(\.(md|txt))?$/i.test(file))
      text += readFileSync(path + "/" + file, "utf8") + "\n";
}
writeFileSync("public/notices.txt", text);
