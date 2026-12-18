# mav_demo - UI & API Test Automation Framework

Automation testing framework for the **mavstore** e-commerce demo (WooCommerce).
Built with **Python**, **pytest**, **selenium** (UI) and **requests** (API). Test reports via **Allure**.

> **Purpose:** a portfolio project demonstrating QA Automation skills:
> framework design, layered architecture, UI and API test automation, test data management, database and API verification, and clean, readable code.

---

## Tech stack

| Purpose              | Tool                                  |
|----------------------|---------------------------------------|
| Test runner          | `pytest`                              |
| UI automation        | `selenium` (Page Object Model)        |
| API testing          | `requests` + `requests-oauthlib` (OAuth 1.0a) |
| Reporting            | `allure-pytest`, `pytest-html`        |
| DB verification      | `PyMySQL` (MySQL, WooCommerce HPOS)   |
| Config / secrets     | `python-dotenv` (`.env`)              |
| Browsers             | Chrome, Firefox (incl. headless)      |

---

## Project structure
```
├── mav_demo/
│ ├── api/
│ │ └── client.py
│ ├── configs/
│ │ └── general_configs.py
│ ├── helpers/
│ │ ├── config_helpers.py
│ │ ├── db_helpers.py
│ │ ├── driver_helper.py
│ │ └── general_helpers.py
│ ├── tests/
│ │ ├── conftest.py
│ │ │
│ │ ├── api_tests/
│ │ │ ├── conftest.py
│ │ │ ├── smoke/
│ │ │ └── regression/
│ │ └── ui_tests/
│ │ ├── conftest.py
│ │ ├── smoke/
│ │ ├── regression/
│ │ └── e2e/
│ └── ui/
│ ├── SeleniumExtended.py
│ └── Pages_and_Locators/
│ ├── Locators/
│ └── Pages/
├── pytest.ini
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```
---

## How the framework is layered

### UI - three levels

1. **`SeleniumExtended`** - low-level wrapper around Selenium explicit waits
   (`wait_and_click`, `wait_and_input_text`, `wait_and_get_text`,
   `wait_for_element_to_have_exact_text`, `is_element_visible`, ...).
   No raw `find_element` in tests.
2. **Page Objects** (`ui/Pages_and_Locators/Pages/`) - business actions on a page
   (`add_product_to_cart_by_name`, `fill_checkout_form`, `order_received_in_message`).
   Locators live separately in `Locators/`.
3. **UI tests** (`tests/ui_tests/`) - only steps and assertions; all logic hidden
   behind page objects and `SeleniumExtended`.

### API - two levels

1. **`WooCommerceClient`** (`api/client.py`) - OAuth 1.0a auth, one `_request` helper,
   CRUD methods for coupons, customers, orders, products (`create_*`, `read_*`,
   `update_*`, `delete_*`).
2. **API tests** (`tests/api_tests/`) - call client methods and assert responses;
   no raw `requests` in tests.

### Helpers

- `config_helpers` - reads `ENV`, `DB_USER`, `DB_PASS` from `.env`; returns base URL
  (dev / test / prod) and DB credentials.
- `general_helpers` - `DataGenerators`: random emails, names, passwords, prices, percents.
- `db_helpers` - read-only DB access (`read_from_db`, `get_order_from_db` via
  WooCommerce HPOS table `wp_wc_orders`).
- `driver_helper` - `create_driver(browser)`: chrome / firefox / headless variants.

---

## Test data & fixtures

- **`data`** - `DataGenerators` instance.
- **`config`** - `GeneralConfig` instance.
- **`api_client`** - `WooCommerceClient` instance.
- **`spawn_coupons` / `spawn_customers` / `spawn_orders` / `spawn_products`** -
  factory fixtures: create N objects via API, return them, register IDs for cleanup.
- **`cleanup_coupons` / `cleanup_customers` / `cleanup_orders` / `cleanup_products`** -
  teardown fixtures: delete created objects via API in `yield` teardown
  (accepts `200`, `404`, `410`).
- **`driver`** (UI only) - Selenium driver, function-scoped, `yield d`, `d.quit()`.
- Screenshot on UI failure via `pytest_runtest_makereport` hook (attached to Allure).

**Integration:** UI tests create their data via API (`spawn_*`), so they do not
depend on hardcoded IDs or manually seeded data. E2E uses name-based dynamic
locators (`add_product_to_cart_by_name`) instead of product IDs.

---

## What this project tests

This framework is built to test a **demo e-commerce website** (an online store imitation)
running on **WooCommerce** (WordPress + MySQL + nginx).

The site is deployed **locally on a virtual machine** using **Docker Compose**
(WordPress, MySQL, nginx containers). The framework talks to it at `http://mavstore`
(see `config_helpers.get_base_url()`), which resolves to the VM via port forwarding.

The store exposes both a **web UI** (catalog, cart, checkout, my account) and a
**WooCommerce REST API** (`/wp-json/wc/v3/...`) — the framework tests both layers.