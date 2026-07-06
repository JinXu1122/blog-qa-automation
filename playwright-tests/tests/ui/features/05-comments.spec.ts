import { test, expect } from '@playwright/test';
import { HomePage, CommentPage } from '../pages';

test.describe('Comments', () => {
  test.beforeEach(async ({ page }) => {
    await page.request.post('/api/test/cleanup');
  });

  test('TC-009: Add comment successfully', async ({ page }) => {
    const homePage = new HomePage(page);
    const commentPage = new CommentPage(page);

    await page.request.post('/api/posts', {
      data: {
        title: 'Post for Comment',
        summary: 'Comment test',
        content: 'Comment content',
        categoryId: null,
      }
    });

    await homePage.goto();
    await page.waitForLoadState('networkidle');
    await homePage.clickFirstPost();
    await page.waitForURL(/\/posts\/\d+/);
    await expect(page.locator('article')).toBeVisible();
    await commentPage.addComment('John', 'Great post!');
    await expect(page.locator('text=Great post!')).toBeVisible();
  });

  test('TC-010: Add multiple comments', async ({ page }) => {
    const homePage = new HomePage(page);
    const commentPage = new CommentPage(page);

    await page.request.post('/api/posts', {
      data: {
        title: 'Post for Comment',
        summary: 'Comment test',
        content: 'Comment content',
        categoryId: null,
      }
    });

    await homePage.goto();
    await page.waitForLoadState('networkidle');
    await homePage.clickPostByTitle('Post for Comment');
    await page.waitForURL(/\/posts\/\d+/);

    await commentPage.addComment('User2', 'Second comment');
    await expect(page.locator('text=Second comment')).toBeVisible();
  });

  test('TC-011: Comment does not increase view count', async ({ page }) => {
    const homePage = new HomePage(page);
    const commentPage = new CommentPage(page);

    await page.request.post('/api/posts', {
      data: {
        title: 'View Count Comment Test',
        summary: 'View count',
        content: 'View content',
        categoryId: null,
      }
    });

    await homePage.goto();
    await page.waitForLoadState('networkidle');

    // Click on the specific post
    await page.locator('article:has-text("View Count Comment Test") a[href^="/posts/"]').click();
    await page.waitForURL(/\/posts\/\d+/);
    await page.waitForTimeout(1000);

    // Verify initial view count is 1
    await expect(page.getByText(/1 Read/)).toBeVisible();

    // Add a comment
    await commentPage.addComment('Tester', 'Nice!');

    // View count should still be 1 (comment doesn't increase it)
    await expect(page.getByText(/1 Read/)).toBeVisible();

    // Go back home and verify
    await homePage.goto();
    await page.waitForLoadState('networkidle');
    await expect(page.locator('article:has-text("View Count Comment Test")')).toContainText('1 Read');
  });
});
