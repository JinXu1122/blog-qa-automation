import { test, expect } from '@playwright/test';
import { CategoryPage, SearchPage, HomePage } from '../pages';

test.describe('Category Filtering', () => {
  test.beforeEach(async ({ page }) => {
    await page.request.post('/api/test/cleanup');
  });

  test('TC-014: Filter posts by category', async ({ page }) => {
    const categoryPage = new CategoryPage(page);

    await page.request.post('/api/posts', {
      data: {
        title: 'Tech Post',
        summary: 'Tech summary',
        content: 'Tech content',
        categoryId: 1,
      }
    });

    await categoryPage.goto();
    await page.waitForLoadState('networkidle');
    await categoryPage.selectCategory('Tech');
    await expect(page).toHaveURL(/\/\?category=tech/);

    const posts = page.locator('article');
    await expect(posts).toHaveCount(1);
    await expect(posts.first().locator('a:text("Tech")')).toBeVisible();
  });

  test('TC-015: Clear filter returns all posts', async ({ page }) => {
    const categoryPage = new CategoryPage(page);

    // Navigate directly to filtered URL
    await page.goto('/?category=tech');
    await page.waitForLoadState('networkidle');

    // Click "All" link to clear filter instead of "Clear Filter" button
    await categoryPage.selectCategory('All');
    await expect(page).toHaveURL('/');

    const response = await page.request.get('/api/posts');
    const allPosts = await response.json();

    const posts = page.locator('article');
    await expect(posts).toHaveCount(allPosts.length);
  });

  test('TC-016: Search text cleared when switching category', async ({ page }) => {
    const searchPage = new SearchPage(page);
    const homePage = new HomePage(page);

    await searchPage.goto();
    await searchPage.search('test');
    await homePage.clickCategory('Tech');
    await expect(searchPage.searchInput).toHaveValue('');
  });
});
