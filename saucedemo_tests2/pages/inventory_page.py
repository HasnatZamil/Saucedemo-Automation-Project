class InventoryPage:
    def __init__(self, page):
        self.page = page

    def _open_menu(self):
        self.page.click("#react-burger-menu-btn")
        self.page.wait_for_selector(".bm-menu-wrap", state="visible")
        self.page.wait_for_timeout(400)

    def _close_menu(self):
        self.page.click("#react-burger-cross-btn")
        self.page.wait_for_timeout(400)

    def reset_app_state(self):
        self._open_menu()
        self.page.click("#reset_sidebar_link")
        self.page.wait_for_timeout(500)
        self._close_menu()

    def logout(self):
        self._open_menu()
        self.page.click("#logout_sidebar_link")
        self.page.wait_for_load_state("networkidle")

    def sort_products(self, value: str):
        self.page.select_option(".product_sort_container", value)
        self.page.wait_for_timeout(500)

    def add_first_n_items(self, n: int):
        for _ in range(n):
            add_btn = self.page.locator("button.btn_primary.btn_inventory").first
            add_btn.wait_for(state="visible")
            add_btn.click()
            self.page.wait_for_timeout(300)

    def add_first_item(self):
        btn = self.page.locator("button.btn_primary.btn_inventory").first
        btn.wait_for(state="visible")
        btn.click()
        self.page.wait_for_timeout(300)

    def get_first_item_name(self) -> str:
        return self.page.locator(".inventory_item_name").first.text_content().strip()

    def go_to_cart(self):
        self.page.click(".shopping_cart_link")
        self.page.wait_for_load_state("networkidle")
