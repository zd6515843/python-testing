from    .dashboard import DashboardPage


class LoginPage:

    def __init__(self, page):
        self.page = page

    def login(self, email, password):
        # loginPage > email@example.com,enter your passsword Login
        self.page.get_by_placeholder("email@example.com").fill(email)
        self.page.get_by_placeholder("enter your passsword").fill(password)
        self.page.get_by_role("button", name="Login").click()

        dashboardPage = DashboardPage(self.page)
        return dashboardPage