import csv
import os
import re
from datetime import datetime
from pathlib import Path

import pytest
from selenium import webdriver
from selenium.common.exceptions import ElementClickInterceptedException, TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

BASE_URL = "https://www.ikea.com/ca/en/"
CART_URL = BASE_URL + "shoppingcart/"
WAIT_SECONDS = 20
DATA_DIR = Path(__file__).resolve().parent.parent / "data"
SHOT_DIR = Path(__file__).resolve().parent.parent / "screenshots"


def read_csv(filename):
    """Read a CSV file from the data folder into a list of dictionaries."""
    with open(DATA_DIR / filename, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def parse_price(text):
    """Turn text like '$1,299.00' or 'Price $ 90.00' into a float (first price found)."""
    match = re.search(r"\$\s*([\d,]+(?:\.\d{2})?)", text)
    assert match, f"No price found in: {text!r}"
    return float(match.group(1).replace(",", ""))


@pytest.fixture
def driver():
    """A fresh Chrome browser for every test, so each test starts with an empty cart."""
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    options.add_argument("--lang=en-CA")
    drv = webdriver.Chrome(options=options)
    yield drv
    drv.quit()


@pytest.fixture
def wait(driver):
    return WebDriverWait(driver, WAIT_SECONDS)


def accept_cookies(driver):
    """Accept the cookie banner if it appears (it can block clicks)."""
    try:
        btn = WebDriverWait(driver, 8).until(
            EC.element_to_be_clickable((By.ID, "onetrust-accept-btn-handler"))
        )
        btn.click()
        WebDriverWait(driver, 5).until(EC.invisibility_of_element_located((By.ID, "onetrust-accept-btn-handler")))
    except TimeoutException:
        pass  # no banner shown this time


def safe_click(driver, element):
    """Click normally; if an overlay is in the way, click through JavaScript instead."""
    try:
        element.click()
    except ElementClickInterceptedException:
        driver.execute_script("arguments[0].click();", element)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Save a screenshot whenever a test fails, as evidence for the defect log."""
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        drv = item.funcargs.get("driver")
        if drv:
            SHOT_DIR.mkdir(exist_ok=True)
            name = re.sub(r"[^\w-]", "_", item.name)
            drv.save_screenshot(str(SHOT_DIR / f"FAILED_{name}_{datetime.now():%H%M%S}.png"))
