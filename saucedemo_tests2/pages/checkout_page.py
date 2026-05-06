class CheckoutPage:
    def __init__(self, page):
        self.page = page

    def fill_customer_info(self, first_name="Test", last_name="User", postal_code="12345"):
        self.page.fill("#first-name", first_name)
        self.page.fill("#last-name", last_name)
        self.page.fill("#postal-code", postal_code)
        self.page.click("#continue")
        self.page.wait_for_load_state("networkidle")

    def get_item_names(self) -> list:
        names = []
        rows = self.page.locator(".cart_item")
        count = rows.count()
        for i in range(count):
            name = rows.nth(i).locator(".inventory_item_name").text_content().strip()
            names.append(name)
        return names

    def get_item_prices(self) -> list:
        prices = []
        rows = self.page.locator(".cart_item")
        count = rows.count()
        for i in range(count):
            price = rows.nth(i).locator(".inventory_item_price").text_content().strip()
            prices.append(price)
        return prices

    def get_subtotal(self) -> str:
        return self.page.locator(".summary_subtotal_label").text_content().strip()

    def get_tax(self) -> str:
        return self.page.locator(".summary_tax_label").text_content().strip()

    def get_total(self) -> str:
        return self.page.locator(".summary_total_label").text_content().strip()

    def finish_purchase(self):
        self.page.click("#finish")
        self.page.wait_for_load_state("networkidle")

    def get_success_header(self) -> str:
        locator = self.page.locator(".complete-header")
        locator.wait_for(state="visible")
        return locator.text_content().strip()
