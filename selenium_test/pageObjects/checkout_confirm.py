from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


class CheckoutConfirmPage():

    def __init__(self, driver):
        self.driver = driver
        self.check_out_button = (By.CSS_SELECTOR, ".btn-success")

        self.location_input = (By.ID, "country")
        self.locationOption = (By.XPATH, "//a[text()='China']")
        self.agree_checkbox = (By.CSS_SELECTOR, ".checkbox.checkbox-primary")
        self.purchase_button = (By.CSS_SELECTOR, ".btn.btn-success.btn-lg")
        self.success_msg = (By.CLASS_NAME, "alert-success")
        self.success_msg_text = "Success! Thank you!"

    def checkout_confirm(self):
        # submit click
        self.driver.find_element(*self.check_out_button).click()

    def enter_delivery_address(self, locationName):
        # input Chi
        self.driver.find_element(*self.location_input).send_keys(locationName)
        # click drop down
        wait = WebDriverWait(self.driver, 10)
        wait.until(expected_conditions.visibility_of_element_located(self.locationOption)).click()

        # click checkbox
        self.driver.find_element(*self.agree_checkbox).click()

        # click Purchase button
        self.driver.find_element(*self.purchase_button).click()

    def verify_message(self):
        assert self.success_msg_text in self.driver.find_element(*self.success_msg).text
