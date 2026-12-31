import { test, expect } from "@playwright/test";
test.use({
  launchOptions: process.platform === "win32" ? { channel: "msedge" } : {},
});
test.setTimeout(90000);
test("export, reset, restore and check all lab links", async ({ page }) => {
  const url =
    process.env.TEST_URL ||
    "http://127.0.0.1:4180/PYTHON_FUNDAMENTALS_-_APPLIED_PROJECTS/";
  await page.goto(url + "#/sessions/01");
  await page.getByText("Mark complete").click();
  await page.goto(url + "#/progress");
  const file = page.waitForEvent("download");
  await page.getByText("Export progress").click();
  const path = await (await file).path();
  page.on("dialog", (d) => d.accept());
  await page.getByText("Reset progress").click();
  await expect(page.getByText("0 of 8 sessions")).toBeVisible();
  await page
    .locator("input[type=file]")
    .setInputFiles({
      name: "invalid.json",
      mimeType: "application/json",
      buffer: Buffer.from("{}"),
    });
  await expect(page.getByRole("status")).toContainText("Invalid backup");
  await page.locator("input[type=file]").setInputFiles(path!);
  await expect(page.getByText("1 of 8 sessions")).toBeVisible();
  await page.goto(url + "#/notebooks");
  await expect(page.locator("main a[download]")).toHaveCount(48);
  for (const file of await page
    .locator("main a[download]")
    .evaluateAll((as) => as.map((a) => (a as HTMLAnchorElement).href))) {
    const n = await (await page.request.get(file)).json();
    expect(n.nbformat).toBe(4);
  }
  await page.goto(url + "#/assessments/final");
  await expect(page.locator("main input")).toHaveCount(30);
  await page.goto(url + "#/assessments/midpoint");
  await expect(page.locator("main input")).toHaveCount(20);
  for (let i = 1; i <= 8; i++) {
    await page.goto(url + "#/assessments/quiz0" + i);
    await expect(page.locator("main input")).toHaveCount(15);
  }
});
