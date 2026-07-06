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
├── api-db-tests/            # Python pytest API & DB tests
│   ├── api_tests/           # API test cases
│   ├── db_tests/            # Database test cases (127 tests)
│   ├── shared/              # Shared utilities
│   ├── conftest.py         # Pytest fixtures
│   ├── pytest.ini
│   └── requirements.txt
├── jmeter-tests/            # JMeter load testing
│   └── test-plans/
│       ├── blog-smoke-test.jmx
│       ├── blog-api-load-test.jmx
│       └── blog-stress-test.jmx
├── security-tests/           # OWASP ZAP security
│   ├── zap-baseline.py
│   ├── zap-api-scan.py
│   └── zap-config.yaml
└── .github/workflows/       # CI/CD pipelines
```

## Tech Stack

| Type | Tool | Purpose |
|------|------|---------|
| **UI/E2E** | Playwright + POM | Modern cross-browser testing |
| **API Testing** | pytest + requests | REST API validation |
| **Database Testing** | pytest + sqlite3 | Schema, constraints, FK, CRUD |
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
cd api-db-tests
pip install -r requirements.txt
pytest api_tests/ -v
```

### 3. DB Tests (pytest)

```bash
cd api-db-tests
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

| Category | Tool | Location | Tests |
|----------|------|----------|-------|
| **UI/E2E** | Playwright | `playwright-tests/tests/ui/features/` | 21 |
| **API** | pytest | `api-db-tests/api_tests/` | 15 |
| **Database** | pytest | `api-db-tests/db_tests/` | 127 |
| **Load** | JMeter | `jmeter-tests/test-plans/` | 3 |
| **Security** | OWASP ZAP | `security-tests/` | 2 |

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

**Total: 127 tests covering 5 tables**

### Test Files

| File | Tests | Coverage |
|------|-------|----------|
| `test_schema.py` | 18 | Table structure, columns, indexes, constraints |
| `test_posts_db.py` | 6 | Posts CRUD operations |
| `test_comments_db.py` | 9 | Comments CRUD + constraints |
| `test_categories_db.py` | 4 | Categories existence & uniqueness |
| `test_tags.py` | 12 | Tags table structure & constraints |
| `test_post_tags.py` | 13 | Many-to-many relationships & cascade |
| `test_data_integrity.py` | 10 | Data integrity validation |
| `test_foreign_keys.py` | 8 | Foreign key relationships |
| `test_constraints.py` | 15 | Constraint validation |
| `test_update_operations.py` | 10 | View count, delete operations |
| `test_search.py` | 10 | Search functionality |
| `test_slug_uniqueness.py` | 13 | Slug uniqueness & format |

### Schema Coverage

| Table | Fields | NOT NULL | Type | FK | Constraints |
|-------|--------|----------|------|-----|-------------|
| **posts** | id, title, summary, content, category_id, created_at, view_count | ✓ | ✓ | ✓ | ✓ |
| **categories** | id, name, slug | ✓ | ✓ | ✓ | ✓ (UNIQUE) |
| **tags** | id, name, slug | ✓ | ✓ | ✓ | ✓ (UNIQUE) |
| **post_tags** | id, post_id, tag_id | ✓ | ✓ | ✓ | ✓ (UNIQUE composite) |
| **comments** | id, post_id, author_name, content, created_at | ✓ | ✓ | ✓ | ✓ |

### Test Categories

| Category | Description |
|----------|-------------|
| **Schema** | Table/column existence, primary keys, indexes |
| **CRUD** | Create, read, update, delete operations |
| **Constraints** | NOT NULL, UNIQUE, type validation |
| **Foreign Keys** | Relationships, cascade delete behavior |
| **Data Integrity** | Content storage, timestamps, defaults |
| **Search** | Full-text search via LIKE queries |

### Run Commands

```bash
# All DB tests
pytest db_tests/ -v

# Specific category
pytest db_tests/test_posts_db.py -v
pytest db_tests/test_foreign_keys.py -v
pytest db_tests/test_schema.py -v

# With markers
pytest db_tests/ -m schema -v
pytest db_tests/ -m foreign_key -v
pytest db_tests/ -m integrity -v

# Coverage report
pytest db_tests/ --cov=db_tests --cov-report=html
```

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


