import { test, expect } from "@playwright/test";
import chapters from "../src/reader.json" with { type: "json" };
import sources from "../sources.json" with { type: "json" };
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
test("each chapter recommends the companion book below the course notebooks", async ({
  page,
}) => {
  await page.goto(url + "#/notebooks");
  await expect(
    page.getByRole("heading", {
      name: "Additional info & exercises from Think Python, 3rd edition",
    }),
  ).toHaveCount(19);
  for (const [i, source] of sources.slice(1, 20).entries()) {
    const id = String(i + 1).padStart(2, "0");
    for (const route of ["book/", "reading/"]) {
      await page.goto(url + "#/" + route + id + "-00");
      const block = page.locator(".original");
      await expect(block).toHaveCount(1);
      await expect(
        block.getByRole("link", { name: "More examples and exercises" }),
      ).toHaveAttribute("href", source.links![0]);
      const mine = page.locator("main a[download]").last();
      expect((await mine.boundingBox())!.y).toBeLessThan(
        (await block.boundingBox())!.y,
      );
    }
  }
});
test("the name opens the course home and the footer opens the main site", async ({
  page,
}) => {
  await page.setViewportSize({ width: 1366, height: 850 });
  for (const route of ["book/07-00", "dashboard", "exam-preparation"]) {
    await page.goto(url + "#/" + route);
    await expect(
      page.getByRole("link", { name: "© Ahmed Salama / ahmedsalama.co" }),
    ).toHaveAttribute("href", "https://www.ahmedsalama.co/");
    await expect(
      page.locator(".brand .logo, .book-byline .logo"),
    ).toBeVisible();
    await page.getByRole("link", { name: "Ahmed Salama, course home" }).click();
    await expect(page).toHaveURL(/#\/$/);
    await expect(page.locator("h1")).toHaveText(
      "Python Fundamentals & Applied Projects",
    );
  }
});
test("browser icons are available", async ({ page }) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await page.goto(url + "#/dashboard");
  await expect(page.locator(".brand .logo")).toBeVisible();
  await page.goto(url);
  await page.getByLabel("Toggle chapters").click();
  await expect(page.locator(".book-byline .logo")).toBeVisible();
  const icons = await page
    .locator('link[rel="icon"], link[rel="apple-touch-icon"]')
    .evaluateAll((l) => l.map((x) => (x as HTMLLinkElement).href));
  expect(icons).toHaveLength(3);
  for (const icon of icons)
    expect((await page.request.get(icon)).headers()["content-type"]).toContain(
      "image/",
    );
});
test("the supplement is one click away", async ({ page }) => {
  for (const width of [390, 1366]) {
    await page.setViewportSize({ width, height: 850 });
    for (const [route, bar] of [
      ["", ".book-toolbar"],
      ["dashboard", "header nav"],
    ]) {
      await page.goto(url + "#/" + route);
      const link = page
        .locator(bar)
        .getByRole("link", { name: "Supplement", exact: true });
      await expect(link).toBeVisible();
      expect(
        await page.evaluate(() => document.body.scrollWidth <= innerWidth),
      ).toBeTruthy();
      // Neighbouring links need a visible space between them.
      const boxes = await page
        .locator(bar + " a:visible:not(.brand)")
        .evaluateAll((l) =>
          l.map((x) => {
            const r = document.createRange();
            r.selectNodeContents(x);
            const { left, right, top } = r.getBoundingClientRect();
            return { left, right, top };
          }),
        );
      for (let i = 1; i < boxes.length; i++)
        if (Math.abs(boxes[i].top - boxes[i - 1].top) < 5)
          expect(boxes[i].left - boxes[i - 1].right).toBeGreaterThan(7);
      await link.click();
      await expect(page.locator("main h1")).toHaveText("Supplementary lessons");
    }
  }
  for (const [label, title] of [
    ["Data types", "Python data types: the complete guide"],
    ["Data structures", "Stacks: last in, first out"],
    ["Go further", "Sorting your way with key"],
  ]) {
    await page.goto(url + "#/");
    await page
      .locator(".book-nav")
      .getByRole("link", { name: label, exact: true })
      .click();
    await expect(page.locator("main h1")).toHaveText(title);
  }
});
