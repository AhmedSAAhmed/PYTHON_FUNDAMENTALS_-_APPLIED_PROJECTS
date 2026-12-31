import { test, expect } from "@playwright/test";
import chapters from "../src/reader.json" with { type: "json" };
const url =
  process.env.TEST_URL ||
  "http://127.0.0.1:4180/PYTHON_FUNDAMENTALS_-_APPLIED_PROJECTS/";
test.use({
  launchOptions: process.platform === "win32" ? { channel: "msedge" } : {},
});
test.setTimeout(120000);
test("read all chapters and work through both project examples", async ({
  page,
  context,
}) => {
  await page.setViewportSize({ width: 1366, height: 850 });
  await context.grantPermissions(["clipboard-read", "clipboard-write"]);
  await page.goto(url);
  await expect(page.locator(".book-nav")).toBeVisible();
  await page.evaluate(() => document.fonts.ready);
  await page.screenshot({ path: "../layoutBook.png" });
  for (const chapter of chapters) {
    await page.goto(url + "#/book/" + chapter[0].key);
    await expect(page.locator("h1")).toHaveText(chapter[0].title);
    await expect(page.locator(".book-part")).toHaveCount(chapter.length);
    if (chapter === chapters[3])
      await page.screenshot({ path: "../layoutChapter.png" });
  }
  await page.goto(url + "#/book/functions");
  await page.getByRole("searchbox").fill("divmod");
  await page
    .locator("main details")
    .first()
    .getByText("1.1. Arithmetic operators", { exact: true })
    .first()
    .click();
  await expect(page).toHaveURL(/01-01$/);
  await expect(page.locator('[id="01-01"]')).toBeInViewport();
  await page.reload();
  await expect(page.locator('[id="01-01"]')).toBeInViewport();
  for (const [key, out] of [
    ["p1-08", "Remaining: AED 300.00"],
    ["p2-08", "done"],
  ]) {
    await page.goto(url + "#/book/" + key);
    const part = page.locator('[id="' + key + '"]');
    await part.getByText("Copy", { exact: true }).click();
    expect(await page.evaluate(() => navigator.clipboard.readText())).toContain(
      "assert",
    );
    await part.getByText("Try it").click();
    await part.getByText("Run code").click();
    await expect(part.locator(".output pre")).toContainText(out, {
      timeout: 35000,
    });
  }
  await page.setViewportSize({ width: 390, height: 844 });
  await page.getByLabel("Toggle chapters").click();
  await page
    .locator(".book-nav")
    .getByText("3. Functions", { exact: true })
    .click();
  await page.getByLabel("Chapter contents", { exact: true }).click();
  await page.locator(".book-toc").getByText("3.2. Parameters").click();
  await expect(page.locator('[id="03-02"]')).toBeInViewport();
  await page.screenshot({ path: "../layoutSmallbook.png" });
});
