import { defineConfig } from "vite";
import { copyFileSync, mkdirSync, cpSync } from "node:fs";
const url = new URL(
  process.env.SITE_URL ||
    "https://ahmedsaahmed.github.io/PYTHON_FUNDAMENTALS_-_APPLIED_PROJECTS/",
);
if (!url.pathname.endsWith("/")) url.pathname += "/";
cpSync("notebooks", "public/notebooks", { recursive: true });
mkdirSync("public/runtime", { recursive: true });
for (const f of [
  "pyodide.js",
  "pyodide.asm.js",
  "pyodide.asm.wasm",
  "python_stdlib.zip",
  "pyodide-lock.json",
  "README.md",
])
  copyFileSync("node_modules/pyodide/" + f, "public/runtime/" + f);
export default defineConfig(({ command, isPreview }) => ({
  base: command === "build" || isPreview ? url.pathname : "/",
  plugins: [
    {
      name: "course-url",
      transformIndexHtml(html) {
        return html.replaceAll("COURSE_URL", url.href);
      },
      generateBundle() {
        this.emitFile({
          type: "asset",
          fileName: "sitemap.xml",
          source:
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>' +
            url.href +
            "</loc></url></urlset>",
        });
      },
    },
  ],
}));
