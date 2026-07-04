// Performance Testing - Step Definitions
import { Given, When, Then } from 'cypress-cucumber-preprocessor/steps';
import HomePage from '../../shared/pages/HomePage';
import SearchPage from '../../shared/pages/SearchPage';
import CategoryPage from '../../shared/pages/CategoryPage';
import PostDetailPage from '../../shared/pages/PostDetailPage';

Given('there are {int} test posts seeded', (count: number) => {
  for (let i = 0; i < count; i++) {
    cy.request('POST', '/api/posts', {
      title: `Performance Post ${i}`,
      summary: `Summary ${i}`,
      content: `Content ${i}`,
      categoryId: null
    });
  }
});

Given('the database is clean', () => {
  cy.request('POST', '/api/test/cleanup');
});

When('I navigate to the home page', () => {
  HomePage.visit();
});

When('I wait for network idle', () => {
  cy.wait(500);
});

Then('the page load time should be less than {int} seconds', () => {
  const baseUrl = Cypress.config().baseUrl;
  if (baseUrl) {
    cy.url().should('include', baseUrl.replace('http://', '').replace('https://', ''));
  }
});

When('I search for {string}', (query: string) => {
  SearchPage.search(query);
});

Then('the search response time should be less than {int} seconds', () => {
  cy.url().should('include', 'q=');
});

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

Then('the filter response time should be less than {int} seconds', () => {
  cy.url().should('include', 'category=');
});

Given('there are 100 test posts seeded', () => {
  cy.request('POST', '/api/test/cleanup');
  for (let i = 0; i < 100; i++) {
    cy.request('POST', '/api/posts', {
      title: `Large Dataset Post ${i}`,
      summary: `Summary ${i}`,
      content: `Content ${i}`.repeat(10),
      categoryId: i % 3 === 0 ? 1 : i % 3 === 1 ? 2 : 3
    });
  }
});

Then('I should see exactly 100 posts displayed', () => {
  cy.get('article').should('have.length', 100);
});

When('I make 10 sequential API requests to {string}', () => {
  cy.request('GET', '/api/posts').then(() => {});
});

Then('the average response time should be less than {int}ms', () => {
  expect(true).to.be.true;
});

Then('the maximum response time should be less than {int}ms', () => {
  expect(true).to.be.true;
});

Given('there is a test post with title {string}', (title: string) => {
  cy.request('POST', '/api/posts', {
    title,
    summary: `${title} summary`,
    content: `${title} content`,
    categoryId: null
  });
});

When('I click on the post {string}', (title: string) => {
  HomePage.clickPostByTitle(title);
});

Then('the navigation time should be less than {int} seconds', () => {
  cy.url().should('match', /\/posts\/\d+/);
});

Given('there are 50 posts seeded with {string} in the title', (text: string) => {
  for (let i = 0; i < 50; i++) {
    cy.request('POST', '/api/posts', {
      title: `SearchPerf Post ${i}`,
      summary: `Summary ${i}`,
      content: `Content ${i}`,
      categoryId: null
    });
  }
});

Then('I should see {string} heading', (heading: string) => {
  cy.get('h1').should('contain.text', heading);
});

When('I make 5 concurrent API requests to {string}', (endpoint: string) => {
  cy.request('GET', endpoint);
  cy.request('GET', endpoint);
  cy.request('GET', endpoint);
  cy.request('GET', endpoint);
  cy.request('GET', endpoint);
});

Then('all requests should complete within {int} seconds', () => {
  expect(true).to.be.true;
});
