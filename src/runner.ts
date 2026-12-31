// Ahmed Salama | Each run owns an opaque frame and a disposable worker.
import { retry } from "./Recover";
const worker = async function (event: MessageEvent) {
  const { files, code, queue } = event.data;
  const scope: any = self;
  const asUrl = (name: string) =>
    URL.createObjectURL(new Blob([files[name]], { type: "text/javascript" }));
  try {
    scope.fetch = async (url: any) => {
      const key = String(url).split("/").pop()!;
      if (!Object.hasOwn(files, key)) throw Error("Offline runtime");
      return new Response(files[key], {
        headers: {
          "Content-Type": key.endsWith("wasm")
            ? "application/wasm"
            : "application/octet-stream",
        },
      });
    };
    scope.importScripts(asUrl("pyodide.js"), asUrl("pyodide.asm.js"));
    let size = 0;
    const send = (line: string) => {
      if ((size += line.length + 1) < 32000) scope.postMessage({ line });
    };
    const py = await scope.loadPyodide({
      indexURL: "https://runtime.invalid/",
      stdin: () => queue.shift(),
      stdout: send,
      stderr: send,
    });
    const result = await py.runPythonAsync(code + "\n");
    py.runPython("import sys; sys.stdout.flush(); sys.stderr.flush()");
    if (typeof result === "string") scope.postMessage({ result });
    scope.postMessage({ done: true });
  } catch (error) {
    scope.postMessage({ error: String(error) });
  }
};
let assets: Promise<Record<string, ArrayBuffer>> | undefined;
export function execute(
  code: string,
  input: string,
  write: (s: string) => void,
  finish: () => void,
  result: (s: string) => void = () => {},
) {
  const frame = document.createElement("iframe");
  frame.hidden = true;
  frame.sandbox.add("allow-scripts");
  frame.srcdoc = `<meta http-equiv="Content-Security-Policy" content="default-src 'none'; worker-src blob:; script-src blob: 'unsafe-inline' 'unsafe-eval'; connect-src 'none'"><script>
onmessage=e=>{if(e.source!==parent)return
const w=new Worker(URL.createObjectURL(new Blob([e.data.script],{type:'text/javascript'})))
w.onmessage=m=>parent.postMessage(m.data,'*')
w.onerror=m=>parent.postMessage({error:m.message},'*')
w.postMessage(e.data)}</script>`;
  const stop = () => {
    clearTimeout(timer);
    window.removeEventListener("message", receive);
    frame.remove();
    finish();
  };
  const receive = (e: MessageEvent) => {
    if (e.source !== frame.contentWindow || !e.data) return;
    if (typeof e.data.line === "string") write(e.data.line + "\n");
    if (typeof e.data.result === "string") result(e.data.result);
    if (e.data.error) write(String(e.data.error));
    if (e.data.done || e.data.error) stop();
  };
  const timer = setTimeout(() => {
    write("Time limit reached. Check loop conditions.");
    stop();
  }, 30000);
  window.addEventListener("message", receive);
  frame.onload = async () => {
    try {
      assets ??= Promise.all(
        [
          "pyodide.js",
          "pyodide.asm.js",
          "pyodide.asm.wasm",
          "python_stdlib.zip",
          "pyodide-lock.json",
        ].map(async (file) => {
          return retry(async () => {
            const r = await fetch(
              import.meta.env.BASE_URL + "runtime/" + file,
              { credentials: "omit" },
            );
            if (!r.ok) throw Error("Cannot load " + file);
            return [file, await r.arrayBuffer()];
          });
        }),
      ).then(Object.fromEntries);
      const files = await assets;
      frame.contentWindow?.postMessage(
        {
          script: "onmessage=" + worker.toString(),
          files,
          code,
          queue: input ? input.split("\n") : [],
        },
        "*",
      );
    } catch (e) {
      assets = undefined;
      write(
        "Python could not be downloaded. Check your connection and run the code again. " +
          String(e),
      );
      stop();
    }
  };
  document.body.append(frame);
  return stop;
}
