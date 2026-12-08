from playwright.sync_api import Playwright

payLoad = {"orders": [{"country": "Canada", "productOrderedId": "6960ea76c941646b7a8b3dd5"}]}


class APIUtil:

    def getToken(self, playwright: Playwright, email, password):
        api_context = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        response = api_context.post(
            "/api/ecom/auth/login",
            data={"userEmail": email, "userPassword": password})
        responseBody = response.json()
        print(f"responseBody: {responseBody}")
        return responseBody["token"]

    def createOrder(self, playwright: Playwright, email, password):
        token = self.getToken(playwright, email, password)

        api_context = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        response = api_context.post(
            "/api/ecom/order/create-order",
            data=payLoad,
            headers={"Authorization": token,
                     "content-type": "application/json"})
        responseBody = response.json()
        print(f"responseBody: {responseBody}")
        print("orderId: " + responseBody["orders"][0])
        return responseBody["orders"][0]
