# homework_ilcarro_selenium

UI test automation project (QA homework) for the **Ilcarro** car-rental web application,
built with **Selenium WebDriver** and **pytest**, using the **Page Object Model** (POM) pattern.

The tests run against the live demo site: <https://icarro-v1.netlify.app/>

---

## Table of Contents

- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
- [Configuration](#configuration)
- [Running Tests](#running-tests)
- [Test Reports & Artifacts](#test-reports--artifacts)
- [How It Works](#how-it-works)
- [License](#license)

---

## Features

- ✅ **Login flow test** — verifies that a valid user can successfully log in
- ✅ **Add-car flow test** — logs in, opens the "Let car work" form, fills it with randomly generated
  data (Faker), submits, and verifies that the form was reset after a successful submission
- 📸 **Screenshots on failure** — automatically saved to `screenshots/` when a test fails
- 🪵 **Structured logging** — logs are written to the console (INFO) and to timestamped files
  in `logs/` (DEBUG)
- 🎧 **Selenium event listener** — the `EventFiringWebDriver` logs every find/click/change-value
  action and exceptions raised by WebDriver
- 🧩 **Page Object Model** — clean separation between page logic (`pages/`) and test logic (`tests/`)
- 🎲 **Random test data** — car data is generated with `Faker` and `random` (make, model, year,
  price, etc.), so every run uses fresh unique values

---

## Tech Stack

| Component          | Technology                          |
| ------------------ | ----------------------------------- |
| Language           | Python 3.14                         |
| UI Automation      | Selenium WebDriver 4.54             |
| Test Framework     | pytest 9.2                          |
| Test Data          | Faker (random data generation)      |
| Configuration      | python-dotenv (`.env`)              |
| Browser            | Google Chrome (WebDriver-managed)   |

> Dependencies are pinned in [`requirements.txt`](requirements.txt).

---

## Project Structure

```
homework_ilcarro_selenium/
├── conftest.py                # Pytest fixtures & hooks
│                              #   - `credentials` (session-scoped, from .env)
│                              #   - `driver` (Chrome wrapped in EventFiringWebDriver)
│                              #   - autouse screenshot-on-failure fixture
├── pytest.ini                 # Pytest configuration (CLI logging, short tracebacks)
├── requirements.txt           # Python dependencies
├── .env.example               # Template for environment variables
├── pages/                     # Page Object Model
│   ├── base_page.py           #   BasePage: find, click, fill, alert handling, Select
│   ├── login_page.py          #   LoginPage: login form interactions & verification
│   └── add_car_page.py        #   AddCarPage: add-car form interactions & verification
├── models/                    # Data models
│   └── car.py                 #   Car dataclass used by the add-car test
├── utils/                     # Support utilities
│   ├── logger_config.py       #   Console + file logging configuration
│   └── selenium_listener.py   #   Selenium event listener (find/click/exception logging)
└── tests/                     # Test cases
    ├── test_login.py          #   Login success flow
    └── test_add_car.py        #   Add car flow with random data
```

---

## Getting Started

### 1. Prerequisites

- Python 3.14+ installed
- Google Chrome installed
- (Optional but recommended) a virtual environment

### 2. Clone & install

```bash
git clone https://github.com/iTosia/homework_ilcarro_selenium.git
cd homework_ilcarro_selenium

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

pip install -r requirements.txt
```

> ChromeDriver is managed automatically by Selenium Manager (bundled with Selenium 4),
> so no manual driver installation is required.

---

## Configuration

Create a `.env` file in the project root (copy from the template):

```bash
cp .env.example .env
```

Then fill in the test credentials:

```
TEST_EMAIL=your_email
TEST_PASSWORD='your_password'
```

| Variable       | Description                       |
| -------------- | --------------------------------- |
| `TEST_EMAIL`   | Email of a valid Ilcarro account  |
| `TEST_PASSWORD`| Password of that account          |

> ⚠️ The `credentials` fixture fails the test run if these variables are missing.

---

## Running Tests

Run the whole suite:

```bash
pytest
```

Run a single test file:

```bash
pytest tests/test_login.py
pytest tests/test_add_car.py
```

Run a single test with verbose output:

```bash
pytest tests/test_login.py::test_login_success -v
```

---

## Test Reports & Artifacts

- **Screenshots:** when a test fails, `conftest.py` saves `screenshots/<test_name>_<timestamp>.png`
- **Logs:** each run writes `logs/test_<timestamp>.log` (DEBUG level, UTF-8);
  the console shows INFO level with the format defined in `pytest.ini`

Both `logs/` and `screenshots/` are listed in `.gitignore` and never committed.

---

## How It Works

### Fixtures (`conftest.py`)

| Fixture                      | Scope    | Purpose                                                          |
| ---------------------------- | -------- | ---------------------------------------------------------------- |
| `credentials`                | session  | Loads `TEST_EMAIL` / `TEST_PASSWORD` from `.env`                 |
| `driver`                     | function | Starts Chrome, navigates to the search page, wraps it in an `EventFiringWebDriver` and quits after the test |
| `save_screenshot_on_failure` | autouse  | Takes a screenshot whenever the test setup or call fails         |

### Page objects

- **`BasePage`** — shared low-level helpers: `find`, `click`, `fill`, `get_alert_text`,
  `accept_alert`, `select_option` (for `<select>` elements).
- **`LoginPage`** — locators and actions for the login navigation link, email/password inputs,
  submit button, the success `OK` alert and the `Log out` button.
- **`AddCarPage`** — actions for every field of the "Let car work" form (city, make, model,
  year, fuel, gear, wheels drive, doors, seats, class, registration number, price, about)
  plus `wait_until_form_cleared()`, which asserts that all fields were reset after submission
  (the `city` field keeps the value `Tel Aviv`, matching the app's behavior).

### Tests

- `test_login_success` — opens the login form, enters valid credentials, submits,
  closes the success alert and asserts that the user is logged in (the `Log out` button is visible).
- `test_add_car` — logs in, builds a `Car` instance with random/Faker-generated values,
  fills the whole form, submits it, and asserts the form was cleared.

### Data models

- **`Car`** (`models/car.py`) — a `@dataclass` describing a vehicle: city, make, model, year,
  fuel, gear, wheels drive, doors, seats, class, registration number, daily price and description.

### Logging

`utils/logger_config.py` configures the root logger once (called from `conftest.py`):

- Console handler → INFO
- File handler (`logs/test_<timestamp>.log`, mode `w`, UTF-8) → DEBUG
- Selenium's own logs are set to WARNING so they don't pollute the output

The Selenium listener (`utils/selenium_listener.py`) logs every WebDriver
`find`, `click`, `change_value` (DEBUG) as well as exceptions (ERROR).

---

## License

This is a homework project. No license is specified.