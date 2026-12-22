import { test, expect } from "@playwright/test";

test("home page loads and displays student roll number", async ({ page }) => {
  await page.goto("http://localhost:3000/");
  await expect(page.locator("body")).toContainText("232033");
});
