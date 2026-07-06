# Blog QA Automation Framework

A comprehensive test automation suite using modern tools for **UI/E2E**, **API**, **Database**, **Load**, and **Security** testing.

## Project Structure

```
blog-qa-automation/
├── playwright-tests/           # Playwright UI/E2E tests
│   ├── tests/ui/
│   │   ├── features/         # .spec.ts test files
│   │   └── pages/           # Page Objects
│   └── playwright.config.ts
├── api-tests/                # Python pytest API tests
│   ├── api_tests/
│   ├── conftest.py
│   └── requirements.txt
├── db-tests/                 # Python pytest DB tests
│   ├── db_tests/
│   ├── conftest.py
│   └── requirements.txt
├── jmeter-tests/            # JMeter load testing
│   └── test-plans/
│       ├── blog-smoke-test.jmx
│       ├── blog-api-load-test.jmx
│       └── blog-stress-test.jmx
├── security-tests/           # OWASP ZAP security
│   ├── zap-baseline.py
│   └── zap-api-scan.py
└── .github/workflows/       # CI/CD pipelines
```

## Tech Stack

| Type | Tool | Purpose |
|------|------|---------|
| **UI/E2E** | Playwright + POM | Modern cross-browser testing |
| **API Testing** | pytest + requests | REST API validation |
| **Database** | pytest + sqlite3 | DB integrity testing |
| **Load Testing** | Apache JMeter | Performance under load |
| **Security** | OWASP ZAP | Vulnerability scanning |
| **CI/CD** | GitHub Actions | Automated pipelines |

## Quick Start

### 1. Playwright UI/E2E Tests

```bash
cd playwright-tests
npm install
npx playwright install chromium
npm test
```

### 2. API Tests (pytest)

```bash
cd api-tests
pip install -r requirements.txt
pytest api_tests/ -v
```

### 3. DB Tests (pytest)

```bash
cd db-tests
pip install -r requirements.txt
pytest db_tests/ -v
```

### 4. Load Tests (JMeter)

```bash
# Install JMeter
brew install jmeter

# Run tests
jmeter -n -t jmeter-tests/test-plans/blog-api-load-test.jmx -l results.jtl
```

### 5. Security Tests (ZAP)

```bash
docker run -t owasp/zap2docker-stable zap-baseline.py -t http://localhost:3000
```

## GitHub Actions CI/CD

| Workflow | Trigger | Purpose |
|----------|---------|---------|
| `playwright.yml` | Push/PR | Playwright UI tests |
| `api-tests.yml` | Push/PR | pytest API tests |
| `db-tests.yml` | Push/PR | pytest DB tests |
| `load-tests.yml` | Push/PR | JMeter load tests |
| `security-tests.yml` | Weekly + PR | OWASP ZAP scans |

## Test Categories

| Category | Tool | Location |
|----------|------|----------|
| **UI/E2E** | Playwright | `playwright-tests/tests/ui/features/` |
| **API** | pytest | `api-tests/api_tests/` |
| **Database** | pytest | `db-tests/db_tests/` |
| **Load** | JMeter | `jmeter-tests/test-plans/` |
| **Security** | OWASP ZAP | `security-tests/` |

## UI/E2E Test Cases (21 tests)

| Feature | Tests | Description |
|---------|-------|-------------|
| Blog Navigation | TC-001, TC-002a, TC-002b | Empty state, navigation buttons |
| Post Creation | TC-003, TC-004 | Create posts with/without category |
| Blog Listing | TC-005, TC-006 | View post detail, category nav visible |
| View Count | TC-007, TC-008 | View count increments on viewing |
| Comments | TC-009, TC-010, TC-011 | Add comments, multiple comments, view count |
| Search | TC-012, TC-012b, TC-013 | Search results, case-insensitive, no results |
| Category Filtering | TC-014, TC-015, TC-016 | Filter by category, clear filter |
| Post Deletion | TC-017, TC-017b, TC-018 | Delete post, cancel delete, 404 handling |

## API Tests (pytest)

- Posts API: CRUD operations, search, filtering
- Comments API: Create, delete comments
- Categories API: List categories

## Database Tests (pytest)

- Posts table: Verify data integrity
- Comments table: Verify foreign key relationships
- Categories table: Verify default data

## Load Tests (JMeter)

| Test Plan | Users | Duration | Purpose |
|-----------|-------|----------|---------|
| `blog-smoke-test.jmx` | 1 | 10s | Quick sanity check |
| `blog-api-load-test.jmx` | 10 | 2 min | Normal load simulation |
| `blog-stress-test.jmx` | 10-100 | 2 min | Find breaking point |

## Security Tests (OWASP ZAP)

- SQL Injection detection
- XSS detection
- Path traversal
- Command injection
- API vulnerability scanning

## Job Market 2026 Relevance

This framework demonstrates:
- **Playwright** - Modern cross-browser testing (growing demand)
- **pytest** - Python automation for API/DB testing
- **JMeter** - Load testing (dominant in enterprise JDs)
- **OWASP ZAP** - Security testing essential
- **CI/CD** - GitHub Actions automation
- **Page Object Model** - Industry standard test design pattern
