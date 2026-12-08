from selenium.webdriver.common.by import By

from .checkout_confirm import CheckoutConfirmPage


class ShopPage:
    def __init__(self, driver):
        self.driver = driver
        self.shop_link = (By.LINK_TEXT, "Shop")
        self.product_card = (By.CSS_SELECTOR, "app-card-list app-card")
        self.product_name = (By.CSS_SELECTOR, "h4 a")
        self.product_add_button = (By.CSS_SELECTOR, "button")
        self.check_out_button = (By.CSS_SELECTOR, ".btn-primary")

    def add_product_to_cart(self, productName):
        # Shop link click
        self.driver.find_element(*self.shop_link).click()

        # click iphoneX Add button
        products = self.driver.find_elements(*self.product_card)
        for product in products:
            # "iphone X":
            if product.find_element(*self.product_name).text == productName:
                product.find_element(*self.product_add_button).click()


    def goToCart(self):
        # Checkout click
        self.driver.find_element(*self.check_out_button).click()
        checkoutConfirmPage = CheckoutConfirmPage(self.driver)
        return checkoutConfirmPage