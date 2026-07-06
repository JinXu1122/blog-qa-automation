import { test, expect } from '@playwright/test';
import { HomePage, CreatePostPage } from '../pages';

test.describe('Post Creation', () => {
  test.beforeEach(async ({ page }) => {
    await page.request.post('/api/test/cleanup');
  });

  test('TC-003: Create post with valid inputs', async ({ page }) => {
    const homePage = new HomePage(page);
    const createPostPage = new CreatePostPage(page);

    await homePage.goto();
    await homePage.clickMainWritePost();

    await createPostPage.fillTitle('Test Post');
    await createPostPage.fillSummary('Test summary');
    await createPostPage.fillContent('Test content');
    await createPostPage.submit();

    await expect(page).toHaveURL('/');
    await page.waitForLoadState('networkidle');
    await expect(page.locator('article:has-text("Test Post")')).toBeVisible();
  });

  test('TC-004: Create post with category', async ({ page }) => {
    const homePage = new HomePage(page);
    const createPostPage = new CreatePostPage(page);

    await homePage.goto();
    await homePage.clickHeaderWritePost();

    await createPostPage.fillTitle('Tech Post');
    await createPostPage.fillSummary('Tech summary');
    await createPostPage.fillContent('Tech content');
    await createPostPage.selectCategory('Tech');
    await createPostPage.submit();

    await expect(page).toHaveURL('/');
    await page.waitForLoadState('networkidle');
    await expect(page.locator('article:has-text("Tech Post")')).toBeVisible();
  });
});
