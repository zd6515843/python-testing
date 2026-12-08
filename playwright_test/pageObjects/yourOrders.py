from .orderDetail import OrderDetailPage


class YourOrdersPage:

    def __init__(self, page):
        self.page = page

    def viewOrderDetail(self, orderId):
        self.page.locator("tr").filter(has_text=orderId).get_by_role("button",name="View").click()

        orderDetailPage = OrderDetailPage(self.page)
        return orderDetailPage