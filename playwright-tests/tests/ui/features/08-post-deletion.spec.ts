import { test, expect } from '@playwright/test';
import { HomePage } from '../pages';

test.describe('Post Deletion', () => {
  test.beforeEach(async ({ page }) => {
    await page.request.post('/api/test/cleanup');
  });

  test('TC-017: Delete post', async ({ page }) => {
    const homePage = new HomePage(page);

    await page.request.post('/api/posts', {
      data: {
        title: 'Post to Delete',
        summary: 'Delete test',
        content: 'Delete content',
        categoryId: null,
      }
    });

    await homePage.goto();
    await page.waitForLoadState('networkidle');
    await expect(page.locator('article:has-text("Post to Delete")')).toBeVisible();

    page.on('dialog', dialog => dialog.accept());
    await homePage.deletePost('Post to Delete');
    await expect(page.locator('article:has-text("Post to Delete")')).not.toBeVisible();
  });

  test('TC-017b: Cancel delete preserves post', async ({ page }) => {
    const homePage = new HomePage(page);

    await page.request.post('/api/posts', {
      data: {
        title: 'Post to Cancel Delete',
        summary: 'Cancel test',
        content: 'Cancel content',
        categoryId: null,
      }
    });

    await homePage.goto();
    await page.waitForLoadState('networkidle');
    await expect(page.locator('article:has-text("Post to Cancel Delete")')).toBeVisible();

    page.on('dialog', dialog => dialog.dismiss());
    await homePage.deletePost('Post to Cancel Delete');
    await expect(page.locator('article:has-text("Post to Cancel Delete")')).toBeVisible();
  });

  test('TC-018: Access invalid/non-existent post', async ({ page }) => {
    await page.goto('/posts/99999');
    const is404 = await page.locator('text=404').isVisible();
    const isNotFound = await page.locator('text=Post not found').isVisible();
    expect(is404 || isNotFound).toBeTruthy();
  });
});
