import { test, expect } from '@playwright/test';
import { HomePage, PostDetailPage } from '../pages';

test.describe('Blog Listing', () => {
  test.beforeEach(async ({ page }) => {
    await page.request.post('/api/test/cleanup');
  });

  test('TC-005: View post detail with all content', async ({ page }) => {
    const homePage = new HomePage(page);
    const postDetailPage = new PostDetailPage(page);

    // Create post via API
    await page.request.post('/api/posts', {
      data: {
        title: 'Detail View Test',
        summary: 'Detail summary',
        content: 'Detail content',
        categoryId: 2, // Life category
      }
    });

    await homePage.goto();
    await page.waitForLoadState('networkidle');

    // Wait for the specific post to appear
    await expect(page.locator('article:has-text("Detail View Test")')).toBeVisible();

    // Click on the specific post
    await page.locator('article:has-text("Detail View Test") a[href^="/posts/"]').click();
    await page.waitForURL(/\/posts\/\d+/);

    await expect(postDetailPage.article).toBeVisible();
    await expect(page.locator('h1')).toHaveText('Detail View Test');
    await expect(page.locator('.text-xl')).toContainText('Detail summary');
    await expect(page.locator('.whitespace-pre-wrap')).toHaveText('Detail content');
    await expect(page.locator('article a:text("Life")')).toBeVisible();
  });

  test('TC-006: Category navigation visible', async ({ page }) => {
    const homePage = new HomePage(page);
    await homePage.goto();
    await expect(page.getByRole('navigation').getByRole('link', { name: 'All' })).toBeVisible();
    await expect(page.getByRole('navigation').getByRole('link', { name: 'Tech' })).toBeVisible();
    await expect(page.getByRole('navigation').getByRole('link', { name: 'Life' })).toBeVisible();
    await expect(page.getByRole('navigation').getByRole('link', { name: 'Thoughts' })).toBeVisible();
  });
});
