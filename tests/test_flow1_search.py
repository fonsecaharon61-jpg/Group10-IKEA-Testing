"""
Flow 1: Product search on IKEA Canada.

Data-driven: search terms come from data/search_terms.csv.
Negative:    nonsense search terms come from data/invalid_search_terms.csv
             and must show IKEA's "no results" message.
"""
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC

from conftest import BASE_URL, accept_cookies, read_csv

SEARCH_BOX = (By.ID, "ikea-search-input")
PRODUCT_CARDS = (By.CSS_SELECTOR, "[data-product-number]")
NO_RESULTS_HEADING = (By.CSS_SELECTOR, "h1.search-summary__heading--zero")
PDP_NAME = (By.CSS_SELECTOR, "h1 .pipcom-price-module__name-decorator")
PDP_PRICE = (By.CSS_SELECTOR, ".pipcom-price-module__current-price")
ADD_TO_CART = (By.XPATH, "//button[contains(normalize-space(.), 'Add to cart')]")


def search_for(driver, wait, term):
    driver.get(BASE_URL)
    accept_cookies(driver)
    box = wait.until(EC.element_to_be_clickable(SEARCH_BOX))
    box.clear()
    box.send_keys(term, Keys.ENTER)
    wait.until(EC.url_contains("/search/"))


@pytest.mark.parametrize("row", read_csv("search_terms.csv"), ids=lambda r: r["search_term"])
def test_search_returns_matching_products(driver, wait, row):
    term, keyword = row["search_term"], row["expected_keyword"].upper()

    search_for(driver, wait, term)
    cards = wait.until(EC.presence_of_all_elements_located(PRODUCT_CARDS))

    # Assertion 1: the search returns at least one product
    assert len(cards) > 0, f"No products returned for '{term}'"

    # Assertion 2: at least one result (not necessarily the first) matches the keyword,
    # because IKEA sometimes lists related products first
    matching = [c for c in cards if keyword in (c.get_attribute("data-product-name") or "").upper()]
    assert matching, f"No result named '{keyword}' among {len(cards)} results for '{term}'"

    # Open the first matching product
    link = matching[0].find_element(By.CSS_SELECTOR, "a.plp-price-module__product-link")
    driver.get(link.get_attribute("href"))

    # Assertion 3: the product page shows the right name, a price and an Add to cart button
    name = wait.until(EC.visibility_of_element_located(PDP_NAME)).text.upper()
    assert keyword in name, f"Product page shows '{name}', expected '{keyword}'"
    price = wait.until(EC.visibility_of_element_located(PDP_PRICE)).text
    assert "$" in price, f"No price shown on the product page: {price!r}"
    assert wait.until(EC.visibility_of_element_located(ADD_TO_CART)).is_displayed()


@pytest.mark.parametrize("row", read_csv("invalid_search_terms.csv"), ids=lambda r: r["search_term"])
def test_invalid_search_shows_no_results_message(driver, wait, row):
    term = row["search_term"]

    search_for(driver, wait, term)
    heading = wait.until(EC.visibility_of_element_located(NO_RESULTS_HEADING))

    # Negative assertions: the no-results message appears and no products are listed
    assert "There are no results" in heading.text, f"Unexpected message: {heading.text!r}"
    assert term in heading.text, "The message should repeat the search term"
    assert len(driver.find_elements(*PRODUCT_CARDS)) == 0, "Products were listed for a nonsense search"
