class CartPage:
    def __init__(self, page):
        self.page = page

    def get_cart_items(self) -> list:
        items = []
        cart_rows = self.page.locator(".cart_item")
        count = cart_rows.count()
        for i in range(count):
            row = cart_rows.nth(i)
            name = row.locator(".inventory_item_name").text_content().strip()
            price = row.locator(".inventory_item_price").text_content().strip()
            items.append({"name": name, "price": price})
        return items

    def proceed_to_checkout(self):
        self.page.click("#checkout")
        self.page.wait_for_load_state("networkidle")
