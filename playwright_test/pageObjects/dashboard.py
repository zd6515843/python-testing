from .yourOrders import YourOrdersPage


class DashboardPage:

    def __init__(self, page):
        self.page = page

    def navYourOrders(self):
        self.page.get_by_role("button", name="ORDERS").click()

        yourOrdersPage = YourOrdersPage(self.page)
        return yourOrdersPage