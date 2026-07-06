import { test, expect } from '@playwright/test';
import { HomePage } from '../pages';

test.describe('Blog Navigation', () => {
  test.beforeEach(async ({ page }) => {
    // Clean database before each test
    await page.request.post('/api/test/cleanup');
  });

  test('TC-001: Empty blog state', async ({ page }) => {
    const homePage = new HomePage(page);
    await homePage.goto();
    await expect(page.locator('text=No posts yet')).toBeVisible();
  });

  test('TC-002a: Navigate via header Write Post button', async ({ page }) => {
    const homePage = new HomePage(page);
    await homePage.goto();
    await homePage.clickHeaderWritePost();
    await expect(page).toHaveURL('/create');
  });

  test('TC-002b: Navigate via main Write Post button', async ({ page }) => {
    const homePage = new HomePage(page);
    await homePage.goto();
    await homePage.clickMainWritePost();
    await expect(page).toHaveURL('/create');
  });
});
