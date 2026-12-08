import json

import pytest
from playwright.sync_api import Playwright


def pytest_addoption(parser):
    parser.addoption("--browser_name", action="store", default="chrome", help="select browser")

def loadUsers():
    with open("data/users_info.json") as f:
        data = json.load(f)
        return data["users"]

@pytest.fixture()
def browserInstance(request, playwright: Playwright):
    browser = request.config.getoption("--browser_name")
    if browser == "chrome":
        browser = playwright.chromium.launch(headless=True)
    elif browser == "firefox":
        browser = playwright.firefox.launch(headless=True)

    context = browser.new_context()
    page = context.new_page()
    page.goto("https://rahulshettyacademy.com/client", wait_until="domcontentloaded")

    yield page

    context.close()
    browser.close()
