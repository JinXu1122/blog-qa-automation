// Category Filtering - Step Definitions
import { Given, When, Then } from 'cypress-cucumber-preprocessor/steps';
import CategoryPage from '../../shared/pages/CategoryPage';
import SearchPage from '../../shared/pages/SearchPage';

Given('there is a {string} post with title {string}', (category: string, title: string) => {
  const categoryMap: Record<string, number> = { 'Tech': 1, 'Life': 2, 'Thoughts': 3 };
  cy.request('POST', '/api/posts', {
    title,
    summary: `${title} summary`,
    content: `${title} content`,
    categoryId: categoryMap[category]
  });
});

When('I click on category {string}', (category: string) => {
  CategoryPage.clickCategory(category);
});

Given('I am viewing {string} category', (category: string) => {
  CategoryPage.visitCategory(category);
});

When('I click clear filter', () => {
  CategoryPage.clickClearFilter();
});

Then('the URL should contain {string}', (urlPart: string) => {
  cy.url().should('include', urlPart);
});

Then('I should see only {string} category posts', (category: string) => {
  cy.get('article').each(($article: JQuery) => {
    cy.wrap($article).get(`a:text-is("${category}")`).should('be.visible');
  });
});

Then('I should be on the home page', () => {
  cy.url().should('eq', Cypress.config().baseUrl + '/');
});

Then('I should see all posts', () => {
  cy.request('GET', '/api/posts').then((response: Cypress.Response<any>) => {
    const postCount = response.body.length;
    cy.get('article').should('have.length', postCount);
  });
});

Given('I have searched for {string}', (query: string) => {
  SearchPage.visit();
  SearchPage.search(query);
});

Then('the search input should be empty', () => {
  SearchPage.searchInput.should('have.value', '');
});
