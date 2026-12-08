import pytest

from conftest import loadUsers
from pageObjects.login import LoginPage
from util.apiBase import APIUtil


@pytest.mark.parametrize("user", loadUsers())
def test_plawright_func01(user, browserInstance, playwright):
    page = browserInstance
    email = user["userEmail"]
    password = user["userPassword"]

    apiUtil = APIUtil()
    orderId = apiUtil.createOrder(playwright, email, password)


    # loginPage > email@example.com,enter your passsword Login
    loginPage = LoginPage(page)
    dashboardPage = loginPage.login(email, password)

    # dashboardPage > ORDERS
    yourOrdersPage = dashboardPage.navYourOrders()

    # yourOrdersPage > View tr
    orderDetailPage = yourOrdersPage.viewOrderDetail(orderId)

    # orderDetailPage > message "Thank you for Shopping With Us" .tagline
    orderDetailPage.verifyMsg()