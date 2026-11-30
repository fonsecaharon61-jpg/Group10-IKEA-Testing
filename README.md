# Group10-IKEA-Testing

BAM-3014 Basics of Software Testing, Final Group Project (Lambton College, Fall 2026).

We act as a small QA team testing the **IKEA Canada** website (https://www.ikea.com/ca/en/) before a major release. This repository holds our Selenium automation for two customer flows.

## The two automated flows

| Flow | What it tests | Data-driven test | Negative test |
|---|---|---|---|
| **Flow 1: Product search** | Searching for a product, finding a matching result and opening its product page | 3 search terms from `data/search_terms.csv` | 2 nonsense searches from `data/invalid_search_terms.csv` must show "There are no results" |
| **Flow 2: Cart and quantity** | Adding a product to the cart and updating the quantity | 3 products and quantities from `data/cart_items.csv` | 2 invalid discount codes from `data/invalid_discount_codes.csv` must show "Please enter a valid discount code." |

### Assertions

**Flow 1: Product search**
- The search returns at least one product.
- At least one result matches the keyword. We check all results, not just the first, because IKEA sometimes lists related products first.
- The product page shows the correct name, a price and an Add to cart button.

**Flow 2: Cart and quantity**
- The cart icon shows 1 item after adding.
- The product in the cart matches the product page.
- The quantity box and cart icon both show the new quantity.
- The cart total equals unit price × quantity.

**Negative tests**
- The correct error or no-results message appears.
- For Flow 2, the discount field is flagged as invalid and the total does not change.

All waits are explicit waits (`WebDriverWait`), with no fixed sleep timers. Every test opens a fresh Chrome window, so each one starts with an empty cart. **The tests stop at the cart and never go to checkout or complete a purchase.**

## Project structure

```
Group10-IKEA-Testing/
├── data/
│   ├── search_terms.csv            # Flow 1 test data
│   ├── invalid_search_terms.csv    # Flow 1 negative test data
│   ├── cart_items.csv              # Flow 2 test data
│   └── invalid_discount_codes.csv  # Flow 2 negative test data
├── tests/
│   ├── conftest.py                 # browser setup, shared helpers, screenshot on failure
│   ├── test_flow1_search.py        # Flow 1
│   └── test_flow2_cart.py          # Flow 2
├── pytest.ini
└── requirements.txt
```

## How to run the tests

**Requirements:** Python 3, Google Chrome and Git. Selenium downloads the matching ChromeDriver automatically.

1. Clone the repository:
   ```
   git clone https://github.com/gbemisolajimoh00-source/Group10-IKEA-Testing.git
   cd Group10-IKEA-Testing
   ```
2. Create and activate a virtual environment:
   ```
   python -m venv .venv
   .venv\Scripts\activate
   ```
   On macOS or Linux, activate it with `source .venv/bin/activate` instead.
3. Install the packages:
   ```
   pip install -r requirements.txt
   ```
4. Run all tests:
   ```
   pytest
   ```
   Or run one flow at a time:
   ```
   pytest tests/test_flow1_search.py
   pytest tests/test_flow2_cart.py
   ```

If a test fails, a screenshot is saved automatically in the `screenshots/` folder as evidence for the defect log.

## Changing the test data

To test different products, search terms or quantities, edit the CSV files in `data/` and run the tests again. No code changes are needed. For example, to change the BILLY quantity, edit its row in `data/cart_items.csv`:

```
/ca/en/p/billy-bookcase-white-20522046/,4
```

## Latest results

Run on Nov 29, 2026 (Windows 11, Chrome, Python 3.14, Selenium 4.53, pytest 9.2):

| Flow | Result | Time |
|---|---|---|
| Flow 1: Product search | 5 passed | 1 min 35 s |
| Flow 2: Cart and quantity | 5 passed | 1 min 36 s |
| **Total** | **10 passed, 0 failed** | |

## Team

| Member | Role |
|---|---|
| Agnes Gbemisola Jimoh | Automation Lead |
| Nicolas Fonseca De Haro | Usability Lead |
| Precious Adesola Ojo | Project Coordinator and Presentation Lead |
| Prasun | Test Plan and Documentation Lead |
| Yatin Singh | Test Cases and Defect Log Lead |
