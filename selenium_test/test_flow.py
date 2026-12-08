import json

import pytest

from pageObjects.login import LoginPage

data_file_path = './data/e2e_data.json'
test_data_path = './data/test_e2e_framework.json'
with open(data_file_path) as f:
    data = json.load(f)
    users = data['users']

@pytest.mark.parametrize("user", users)
def test_e2e_func01(browserInstance, user):
    driver = browserInstance
    username = user['userEmail']
    password = user['userPassword']

    loginPage = LoginPage(driver)
    shopPage = loginPage.login(username, password)

    shopPage.add_product_to_cart("iphone X")
    checkoutConfirmPage = shopPage.goToCart()

    checkoutConfirmPage.checkout_confirm()
    checkoutConfirmPage.enter_delivery_address("Chi")
    checkoutConfirmPage.verify_message()

# rm -rf report && pytest test_flow.py -n 2 --html=report/report.html