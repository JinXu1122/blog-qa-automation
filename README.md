# Cypress E2E Automation Framework

A modern E2E testing framework using **Cypress**, **Cucumber/Gherkin**, **TypeScript**, and **GitHub Actions**.

## Tech Stack

| Technology | Purpose |
|------------|---------|
| Cypress 13 | E2E test automation |
| Cucumber/Gherkin | BDD-style test scenarios |
| TypeScript | Type-safe step definitions |
| GitHub Actions | CI/CD automation |
| Page Object Model | Reusable page abstractions |

## Project Structure

```
cypress-e2e/
├── tests/
│   ├── api/                          # API tests
│   │   ├── features/
│   │   │   ├── posts-api.feature
│   │   │   ├── comments-api.feature
│   │   │   └── categories-api.feature
│   │   └── step_definitions/
│   │       ├── posts-api.ts
│   │       ├── comments-api.ts
│   │       └── categories-api.ts
│   ├── ui/                           # UI/Functional tests
│   │   ├── features/
│   │   │   ├── blog-navigation.feature
│   │   │   ├── blog-listing.feature
│   │   │   ├── comments.feature
│   │   │   ├── search.feature
│   │   │   ├── category-filtering.feature
│   │   │   └── post-deletion.feature
│   │   └── step_definitions/
│   │       ├── blog-navigation.ts
│   │       ├── blog-listing.ts
│   │       ├── comments.ts
│   │       ├── search.ts
│   │       ├── category-filtering.ts
│   │       └── post-deletion.ts
│   ├── performance/                   # Performance tests
│   │   ├── features/
│   │   │   └── performance-testing.feature
│   │   └── step_definitions/
│   │       └── performance-testing.ts
│   └── shared/                        # Shared utilities
│       ├── pages/                     # Page Object Models
│       │   ├── HomePage.ts
│       │   ├── CreatePostPage.ts
│       │   ├── PostDetailPage.ts
│       │   ├── SearchPage.ts
│       │   ├── CategoryPage.ts
│       │   ├── CommentPage.ts
│       │   └── index.ts
│       └── support/
│           └── e2e.ts                 # Cypress support file
├── .github/
│   └── workflows/
│       └── cypress-e2e.yml           # GitHub Actions workflow
├── cypress.config.ts                 # Cypress configuration
├── package.json
├── tsconfig.json
└── README.md
```

## Test Categories

| Category | Description | Location |
|----------|-------------|----------|
| **UI** | End-to-end browser tests | `tests/ui/` |
| **API** | REST API endpoint tests | `tests/api/` |
| **Performance** | Load & response time tests | `tests/performance/` |
| **Shared** | Page Objects & support files | `tests/shared/` |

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

### Run Specific Test Category

```bash
# UI tests only
npx cypress run --spec "tests/ui/features/**/*.feature"

# API tests only
npx cypress run --spec "tests/api/features/**/*.feature"

# Performance tests only
npx cypress run --spec "tests/performance/features/**/*.feature"
```

## Test Scenarios

### UI Tests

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

### API Tests

| Endpoint | Methods Tested |
|----------|----------------|
| `/api/posts` | GET (list, search, filter), POST (create) |
| `/api/posts/:id` | GET (single), DELETE |
| `/api/comments` | POST (create), DELETE |
| `/api/categories` | GET (list) |
| `/api/test/cleanup` | POST (reset database) |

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
- **Mochawesome reports**: HTML test reports generated

## Writing New Tests

### 1. Create a Feature File

**UI Test:**
```gherkin
@ui @smoke
Feature: My Feature
  As a user
  I want to do something
  So that I can achieve a goal

  Scenario: My test case
    Given I am on the home page
    When I click a button
    Then I should see a result
```

**API Test:**
```gherkin
@api
Feature: Posts API
  Scenario: GET /api/posts returns all posts
    When I send a GET request to "/api/posts"
    Then the response status should be 200
```

### 2. Create Step Definitions

**UI Steps:**
```typescript
import { Given, When, Then } from 'cypress-cucumber-preprocessor/steps';
import HomePage from '../../shared/pages/HomePage';

Given('I am on the home page', () => {
  HomePage.visit();
});

When('I click a button', () => {
  HomePage.writePostButton.click();
});

Then('I should see a result', () => {
  cy.get('.result').should('be.visible');
});
```

**API Steps:**
```typescript
import { When, Then } from 'cypress-cucumber-preprocessor/steps';

When('I send a GET request to {string}', (endpoint: string) => {
  cy.request('GET', endpoint).then((response) => {
    cy.wrap(response).as('lastResponse');
  });
});

Then('the response status should be {int}', (status: number) => {
  cy.get('@lastResponse').should((response: any) => {
    expect(response.status).to.eq(status);
  });
});
```

### 3. Update Page Objects

Add methods to existing Page Objects in `tests/shared/pages/`:

```typescript
// tests/shared/pages/MyPage.ts
export class MyPage {
  get myButton() {
    return cy.get('button');
  }

  clickButton() {
    this.myButton.click();
  }
}

export default new MyPage();
```

## Tags

Use tags to filter tests:

| Tag | Purpose |
|-----|---------|
| `@smoke` | Critical path tests |
| `@regression` | Full regression suite |
| `@ui` | UI/Functional tests |
| `@api` | API-level tests |
| `@performance` | Performance tests |
| `@posts` | Post-related tests |
| `@comments` | Comment-related tests |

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

- Run `npx tsc --noEmit` to check for type errors
- Ensure all Page Objects and step definitions are properly typed
- Check `tsconfig.json` includes `tests/**/*.ts`
