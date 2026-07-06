import { test, expect } from '@playwright/test';
import { SearchPage } from '../pages';

test.describe('Search', () => {
  test.beforeEach(async ({ page }) => {
    await page.request.post('/api/test/cleanup');
  });

  test('TC-012: Search with matching results', async ({ page }) => {
    const searchPage = new SearchPage(page);

    await page.request.post('/api/posts', {
      data: {
        title: 'Next.js Guide',
        summary: 'Next.js tutorial',
        content: 'Next.js content',
        categoryId: null,
      }
    });

    await searchPage.goto();
    await searchPage.search('Next.js');
    await expect(page).toHaveURL(/\/\?q=Next\.js/);
    await expect(page.locator('text=Next.js Guide').first()).toBeVisible();
  });

  test('TC-012b: Search is case-insensitive', async ({ page }) => {
    const searchPage = new SearchPage(page);

    await page.request.post('/api/posts', {
      data: {
        title: 'JavaScript Tutorial',
        summary: 'JS learning',
        content: 'JavaScript content',
        categoryId: null,
      }
    });

    await searchPage.goto();
    await searchPage.search('javascript');
    await expect(page.locator('text=JavaScript Tutorial').first()).toBeVisible();

    await searchPage.clearSearch();
    await searchPage.searchButton.click();
    await expect(page).toHaveURL('/');

    const dbCount = await searchPage.getPostCount();
    await expect(page.locator('article')).toHaveCount(dbCount);

    await searchPage.search('javaScript');
    await expect(page.locator('text=JavaScript Tutorial').first()).toBeVisible();
  });

  test('TC-013: Search with no matching results', async ({ page }) => {
    const searchPage = new SearchPage(page);
    await searchPage.goto();
    await searchPage.search('xyz123');
    await expect(page.locator('text=No posts yet')).toBeVisible();
  });
});
