# mav_demo - UI & API Test Automation Framework

Automation testing framework for the **mavstore** e-commerce demo site (WooCommerce).
Written in **Python**, uses **pytest** as the test runner. UI layer is built on **Selenium**,
API layer (in progress) will use **requests**. Test reports - via **Allure** (in progress).

> **Status:** UI tests are functional (smoke, regression, e2e). API layer is a work in progress.

---

## Tech stack

| Purpose              | Tool                          |
|----------------------|-------------------------------|
| Test runner          | `pytest`                      |
| UI automation        | `selenium` (Page Object)      |
| API testing          | `requests` *(planned)*        |
| Reporting            | `allure-pytest` *(planned)*, `pytest-html` |
| DB verification      | `PyMySQL`                     |
| Config / secrets     | `python-dotenv` (`.env`)      |
| Browsers             | Chrome, Firefox (incl. headless) |

---

### UI layer - three levels

The UI framework is layered so that each level hides the details of the one below:

1. **`SeleniumExtended`** - low-level wrapper around Selenium's `WebDriverWait` / `expected_conditions`.
   Every interaction goes through it (`wait_and_click`, `wait_and_input_text`, `wait_and_get_text`,
   `wait_for_element_to_have_exact_text`, `is_element_visible`, ...). No raw `find_element` in tests.
2. **Page Objects** (`ui/Pages_and_Locators/Pages/`) - business actions on a page
   (`add_album_to_cart`, `fill_checkout_form`, `order_received_in_message`).
   Locators live separately in `Locators/`.
3. **Tests** (`tests/ui_tests/`) - scenarios that combine page objects and assert results.
   Split into `smoke`, `regression`, `e2e`.

### API layer - work in progress

Planned: `WooCommerceClient` (requests + basic auth) and API fixtures for data preparation
(create product / coupon / order, cleanup via API).

---

## Setup

### 1. Clone and install dependencies

```bash
git clone <repo-url>
cd mav-demo
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt