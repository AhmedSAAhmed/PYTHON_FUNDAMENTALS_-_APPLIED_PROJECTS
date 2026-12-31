import { test, expect } from "@playwright/test";
test.setTimeout(120000);
test.use({
  launchOptions: process.platform === "win32" ? { channel: "msedge" } : {},
});
test("errors, offline Python and timeout recovery", async ({ page }) => {
  const url =
    process.env.TEST_URL ||
    "http://127.0.0.1:4180/PYTHON_FUNDAMENTALS_-_APPLIED_PROJECTS/";
  const loads: string[] = [];
  page.on("request", (req) => {
    if (req.url().includes("/runtime/")) loads.push(req.url());
  });
  await page.goto(url + "#/playground");
  const run = page.getByText("Run code");
  const out = page.locator(".output pre");
  await expect(run).toBeVisible();
  expect(loads).toHaveLength(0);
  for (const [code, expected] of [
    ['raise ValueError("test case")', "ValueError: test case"],
    ["while True: pass", "Time limit reached"],
    [
      'import js\ntry:\n    await js.fetch("https://runtime.invalid/blocked")\nexcept Exception:\n    print("Network unavailable")',
      "Network unavailable",
    ],
  ]) {
    await page.locator(".cm-content").click();
    await page.keyboard.press("Control+a");
    await page.keyboard.insertText(code);
    await run.click();
    await expect(out).toContainText(expected, { timeout: 40000 });
  }
  expect(loads.length).toBe(5);
});
