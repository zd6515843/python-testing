from selenium.webdriver.common.by import By

from .shop import ShopPage


class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.user_input = (By.ID, "username")
        self.user_password = (By.ID, "password")
        self.sign_button = (By.ID, "signInBtn")

    def login(self, username, password):
        self.driver.find_element(*self.user_input).send_keys(username)
        self.driver.find_element(*self.user_password).send_keys(password)
        self.driver.find_element(*self.sign_button).click()

        shopPage = ShopPage(self.driver)
        return shopPage
