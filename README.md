# Cypress E2E Automation Framework

A modern E2E testing framework using **Cypress**, **Cucumber/Gherkin**, and **GitHub Actions**.

## Tech Stack

| Technology | Purpose |
|------------|---------|
| Cypress 13 | E2E test automation |
| Cucumber/Gherkin | BDD-style test scenarios |
| TypeScript | Type-safe step definitions |
| GitHub Actions | CI/CD automation |

## Project Structure

```
cypress-e2e/
├── cypress/
│   ├── config/
│   │   └── cypress.config.ts          # Cypress configuration
│   ├── e2e/
│   │   ├── features/                  # Gherkin feature files
│   │   │   ├── blog-navigation.feature
│   │   │   ├── blog-listing.feature
│   │   │   ├── comments.feature
│   │   │   ├── search.feature
│   │   │   ├── category-filtering.feature
│   │   │   ├── post-deletion.feature
│   │   │   └── performance-testing.feature
│   │   └── step_definitions/          # Step definition files
│   │       ├── blog-navigation.ts
│   │       ├── blog-listing.ts
│   │       ├── comments.ts
│   │       ├── search.ts
│   │       ├── category-filtering.ts
│   │       ├── post-deletion.ts
│   │       └── performance-testing.ts
│   ├── pages/                         # Page Object Models
│   │   ├── HomePage.ts
│   │   ├── CreatePostPage.ts
│   │   ├── PostDetailPage.ts
│   │   ├── SearchPage.ts
│   │   ├── CategoryPage.ts
│   │   ├── CommentPage.ts
│   │   └── index.ts
│   └── support/
│       ├── e2e.ts                    # Cypress support file
│       └── commands.ts                # Custom commands
├── .github/
│   └── workflows/
│       └── cypress-e2e.yml          # GitHub Actions workflow
├── package.json
├── tsconfig.json
└── README.md
```

## Installation

```bash
# Install dependencies
npm install

# Install Cypress browsers
npx cypress install --browser chromium
```

## Running Tests

### Interactive Mode (Test Runner)

```bash
npm run cypress:open
```

### Headless Mode

```bash
npm run test
```

### Headed Mode

```bash
npm run test:headed
```

## Test Scenarios

### Smoke Tests

| ID | Feature | Scenario |
|----|---------|----------|
| TC-001 | Navigation | Empty blog state |
| TC-002a | Navigation | Navigate via header Write Post button |
| TC-002b | Navigation | Navigate via main Write Post button |
| TC-003 | Create Post | Create post with valid inputs |
| TC-004 | Create Post | Create post with category |
| TC-005 | Listing | View post detail with all content |
| TC-006 | Navigation | Category navigation visible |
| TC-007 | View Count | Viewing post increases view count |
| TC-009 | Comments | Add comment successfully |
| TC-010 | Comments | Add multiple comments |
| TC-012 | Search | Search with matching results |
| TC-012b | Search | Search is case-insensitive |
| TC-013 | Search | Search with no matching results |
| TC-014 | Category | Filter posts by category |
| TC-015 | Category | Clear filter returns all posts |
| TC-017 | Deletion | Delete post |
| TC-017b | Deletion | Cancel delete preserves post |
| TC-018 | Edge Case | Access invalid/non-existent post |

### Performance Tests

| ID | Scenario |
|----|----------|
| TC-019 | Home page loads within acceptable time |
| TC-020 | Search response time is acceptable |
| TC-021 | Category filter response time is acceptable |
| TC-022 | Performance with large dataset (100 posts) |
| TC-023 | API response time consistency |
| TC-024 | Navigation performance between pages |
| TC-025 | Search with large dataset performance |
| TC-026 | Concurrent API requests performance |

## GitHub Actions CI/CD

The workflow runs on:
- Push to `main`, `master`, or `develop` branches
- Pull requests to these branches
- Manual trigger via `workflow_dispatch`

### Workflow Features

- **Parallel execution**: Tests run across 3 containers
- **Artifact upload**: Screenshots and videos saved on failure
- ** Mochawesome reports**: HTML test reports generated

## Writing New Tests

### 1. Create a Feature File

```gherkin
Feature: My Feature
  As a user
  I want to do something
  So that I can achieve a goal

  @smoke
  Scenario: My test case
    Given I am on the home page
    When I click a button
    Then I should see a result
```

### 2. Create Step Definitions

```typescript
import { Given, When, Then } from 'cypress-cucumber-preprocessor/steps';

Given('I am on the home page', () => {
  cy.visit('/');
});

When('I click a button', () => {
  cy.get('button').click();
});

Then('I should see a result', () => {
  cy.get('.result').should('be.visible');
});
```

### 3. Update Page Objects

Add methods to existing Page Objects or create new ones in `cypress/pages/`:

```typescript
// cypress/pages/MyPage.ts
export class MyPage {
  readonly myButton = () => cy.get('button');

  clickButton() {
    this.myButton().click();
  }
}
```

## Tags

Use tags to filter tests:

| Tag | Purpose |
|-----|---------|
| `@smoke` | Critical path tests |
| `@regression` | Full regression suite |
| `@performance` | Performance tests |
| `@api` | API-level tests |

Run tagged tests:
```bash
npx cypress run --tag smoke
```

## Troubleshooting

### Cypress not finding elements

- Use `cy.get()` with specific selectors
- Avoid XPath (not recommended in Cypress)
- Use `cy.contains()` for text-based matching

### Network requests failing

- Ensure the application is running at `http://localhost:3000`
- Check API endpoints match the backend

### TypeScript errors

- Run `npx tsc --init` to generate tsconfig.json
- Ensure all Page Objects and step definitions are properly typed
