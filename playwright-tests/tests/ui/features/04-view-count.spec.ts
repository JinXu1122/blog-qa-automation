import { test, expect } from '@playwright/test';
import { HomePage } from '../pages';

test.describe('View Count', () => {
  test.beforeEach(async ({ page }) => {
    await page.request.post('/api/test/cleanup');
  });

  test('TC-007: Viewing post increases view count', async ({ page }) => {
    const homePage = new HomePage(page);

    // Create post via API
    await page.request.post('/api/posts', {
      data: {
        title: 'View Count Test',
        summary: 'View count',
        content: 'View content',
        categoryId: null,
      }
    });

    // Go to home and verify initial state
    await homePage.goto();
    await page.waitForLoadState('networkidle');

    // Verify post exists with 0 reads
    await expect(page.locator('article:has-text("View Count Test")')).toBeVisible();
    await expect(page.locator('article:has-text("View Count Test")')).toContainText('0 Read');

    // Click on the post
    await page.locator('article:has-text("View Count Test") a[href^="/posts/"]').click();
    await page.waitForURL(/\/posts\/\d+/);
    await page.waitForTimeout(3000);

    // Verify view count increased to 1 on detail page
    await expect(page.getByText(/1 Read/)).toBeVisible();

    // Go back home and verify count is still 1
    await homePage.goto();
    await page.waitForLoadState('networkidle');
    await expect(page.locator('article:has-text("View Count Test")')).toContainText('1 Read');
  });

  test('TC-008: Repeated viewing increases count each time', async ({ page }) => {
    const homePage = new HomePage(page);

    // Create post via API
    await page.request.post('/api/posts', {
      data: {
        title: 'View Count Test 2',
        summary: 'View count 2',
        content: 'View content 2',
        categoryId: null,
      }
    });

    await homePage.goto();
    await page.waitForLoadState('networkidle');

    // First view
    await page.locator('article:has-text("View Count Test 2") a[href^="/posts/"]').click();
    await page.waitForURL(/\/posts\/\d+/);
    await page.waitForTimeout(3000);
    await expect(page.getByText(/1 Read/)).toBeVisible();

    // Second view
    await homePage.goto();
    await page.waitForLoadState('networkidle');
    await page.locator('article:has-text("View Count Test 2") a[href^="/posts/"]').click();
    await page.waitForURL(/\/posts\/\d+/);
    await page.waitForTimeout(3000);
    await expect(page.getByText(/2 Read/)).toBeVisible();
  });
});
