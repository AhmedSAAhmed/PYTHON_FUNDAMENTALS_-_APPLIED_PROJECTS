import { test, expect } from "@playwright/test";
const url =
  process.env.TEST_URL ||
  "http://127.0.0.1:4180/PYTHON_FUNDAMENTALS_-_APPLIED_PROJECTS/";
test.use({
  launchOptions: process.platform === "win32" ? { channel: "msedge" } : {},
  reducedMotion: "reduce",
});
test.setTimeout(150000);
test("course routes, layouts and persistence", async ({ page }) => {
  const errors: string[] = [];
  page.on("pageerror", (e) => errors.push(e.message));
  await page.goto(url);
  await expect(page.getByText("Run code")).toBeVisible();
  for (const width of [390, 768, 1024, 1366, 1440, 1920]) {
    await page.setViewportSize({ width, height: 850 });
    await page.evaluate(() => document.fonts.ready);
    expect(
      await page.evaluate(() => document.body.scrollWidth <= innerWidth),
    ).toBeTruthy();
    if (width === 1366 || width === 390)
      await page.screenshot({ path: "../layout" + width + ".png" });
  }
  await page.keyboard.press("Tab");
  expect(
    await page.evaluate(
      () => getComputedStyle(document.activeElement!).outlineStyle,
    ),
  ).toBe("solid");
  await page.getByLabel("Light theme").click();
  await expect(page.locator("html")).toHaveAttribute("data-theme", "dark");
  await page.getByLabel("Light theme").click();
  await page.getByText("Start Session 1").click();
  await page.getByText("Mark complete").click();
  await page.getByText("Bookmark", { exact: true }).click();
  await page.reload();
  await expect(page.getByText("Remove bookmark")).toBeVisible();
  await expect(page.locator("html")).toHaveAttribute("data-theme", "light");
  await page.keyboard.press("Control+k");
  await page.getByRole("searchbox").fill("ValueError");
  await expect(page.locator("main .row").first()).toBeVisible();
  for (const route of [
    "homework",
    "projects",
    "projects/1",
    "projects/2",
    "playground",
    "visuals",
    "visuals/20",
    "optional",
    "optional/12",
    "reading/01-02",
    "reading/19-00",
    "notebooks",
    "debugging/D02",
    "exercises",
    "exercises/E120",
    "assessments",
    "glossary",
    "progress",
    "downloads",
  ]) {
    await page.goto(url + "#/" + route);
    await expect(page.locator("main h1")).toBeVisible();
    await page.waitForTimeout(110);
  }
  await page.goto(url + "#/curriculum");
  await expect(page).toHaveURL(/#\/dashboard$/);
  await expect(page.getByRole("link", { name: /curriculum/i })).toHaveCount(0);
  await page.goto(url + "#/downloads");
  await expect(page.locator("main a[download]").first()).toBeVisible();
  for (const href of await page
    .locator("main a[download]")
    .evaluateAll((links) => links.map((a) => (a as HTMLAnchorElement).href))) {
    const res = await page.request.get(href);
    expect(res.ok()).toBeTruthy();
    expect((await res.body()).toString("ascii", 0, 2)).toMatch(/PK|%P/);
  }
  await page.goto(url + "#/assessments/diagnostic");
  await page.getByRole("textbox").first().fill("30");
  await page.getByText("Check answers").click();
  await expect(page.getByText("7%", { exact: true })).toBeVisible();
  await page.getByText("Retake").click();
  await expect(page.getByRole("textbox").first()).toHaveValue("");
  expect(errors).toEqual([]);
});
test("isolated Python and termination", async ({ page }) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await page.goto(url);
  const run = page.getByText("Run code", { exact: true });
  const out = page.locator(".output pre");
  const edit = async (s: string) => {
    await page.locator(".cm-content").click();
    await page.keyboard.press("Control+a");
    await page.keyboard.insertText(s);
  };
  await edit("print('Balance: AED',500-30)");
  await run.click();
  await expect(out).toContainText("Balance: AED 470", { timeout: 35000 });
  await edit("while True: pass");
  await run.click();
  await page.getByText("Stop", { exact: true }).click();
  await expect(out).toContainText("Stopped.");
  await edit(
    "import js\nprint(hasattr(js,'localStorage'),hasattr(js,'document'),hasattr(js,'cookieStore'))\nprint(input())",
  );
  await page.locator("summary").first().click();
  await page.locator("textarea").last().fill("receipt");
  await run.click();
  await expect(out).toContainText("False False", { timeout: 35000 });
  await expect(out).toContainText("receipt");
  await page.reload();
  await expect(page.locator(".cm-content")).toContainText("import js");
});
test("interrupted downloads are retried, then offer a reload", async ({
  page,
}) => {
  // One dropped stylesheet and one dropped lesson file must repair themselves.
  let css = 0,
    part = 0,
    python = 0;
  await page.route(/assets\/index-.*\.css/, (r) =>
    css++ ? r.continue() : r.abort("connectionreset"),
  );
  await page.route(/assets\/Exam-.*\.js/, (r) =>
    part++ ? r.continue() : r.abort("connectionreset"),
  );
  await page.route(/runtime\/python_stdlib\.zip/, (r) =>
    python++ ? r.continue() : r.abort("connectionreset"),
  );
  await page.goto(url + "#/practice/L01");
  await expect(page.locator("main h1")).toBeVisible({ timeout: 15000 });
  await expect(page.locator(".wrap").first()).toHaveCSS("max-width", "1440px");
  expect(css).toBeGreaterThan(1);
  await page.goto(url + "#/playground");
  await page.getByText("Run code").click();
  await expect(page.locator(".output pre")).toContainText("Balance: AED 445", {
    timeout: 35000,
  });
  expect(python).toBeGreaterThan(1);
});
test("a lost lesson or course file shows a reload button that works", async ({
  page,
}) => {
  await page.route(/assets\/Exam-.*\.js/, (r) => r.abort("connectionreset"));
  await page.goto(url + "#/supplement");
  await expect(page.getByText("This page did not load completely")).toBeVisible(
    { timeout: 20000 },
  );
  await expect(page.locator("header")).toBeVisible();
  await page.unroute(/assets\/Exam-.*\.js/);
  await page.getByText("Reload the page").click();
  await expect(page.locator("main h1")).toHaveText("Supplementary lessons");
  await page.route(/assets\/index-.*\.js/, (r) => r.abort("connectionreset"));
  await page.reload();
  await expect(
    page.getByText("The course did not load completely"),
  ).toBeVisible({ timeout: 20000 });
  await page.unroute(/assets\/index-.*\.js/);
  await page.getByText("Reload the page").click();
  await expect(page.locator("main h1")).toHaveText("Supplementary lessons");
});
