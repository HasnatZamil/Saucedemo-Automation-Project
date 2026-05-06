# SauceDemo Automation Tests – Module 17 Assignment

Automated test suite for [https://www.saucedemo.com/](https://www.saucedemo.com/) using **Python + Playwright + pytest**.

---

## Project Structure

```
saucedemo_tests/
├── conftest.py
├── pytest.ini
├── requirements.txt
├── README.md
├── pages/
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
└── tests/
    ├── test_q1_locked_user.py
    ├── test_q2_standard_user.py
    └── test_q3_performance_glitch_user.py
```

---

## Setup

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Install MS Edge browser for Playwright

```bash
playwright install msedge
```

---

## Running the Tests

### All tests together (sequential)

```bash
pytest -v
```

### Individual tests

```bash
pytest -v tests/test_q1_locked_user.py
pytest -v tests/test_q2_standard_user.py
pytest -v tests/test_q3_performance_glitch_user.py
```

---

## Test Scenarios

| Test | User                      | Scenario                                                                                            |
| ---- | ------------------------- | --------------------------------------------------------------------------------------------------- |
| Q1   | `locked_out_user`         | Login → verify error message                                                                        |
| Q2   | `standard_user`           | Login → reset state → add 3 items → checkout → verify → success → reset → logout                    |
| Q3   | `performance_glitch_user` | Login → reset state → filter Z to A → add first item → checkout → verify → success → reset → logout |

**Password for all users:** `secret_sauce`
