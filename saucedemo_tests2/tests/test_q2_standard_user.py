"""
Q2 [Mark 50]
Login with standard_user → reset App State → add 3 items to cart →
navigate to checkout → verify product names & total price →
finish purchase → verify success message → reset App State → logout.
"""

import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


class TestStandardUserPurchase:

    def test_standard_user_purchase_journey(self, page):
        login_page = LoginPage(page)
        inventory_page = InventoryPage(page)
        cart_page = CartPage(page)
        checkout_page = CheckoutPage(page)

        # Login
        login_page.navigate()
        login_page.login("standard_user", "secret_sauce")
        assert "inventory" in page.url, "Login failed – not on inventory page"
        print("\n[Q2] Logged in as standard_user")

        # Reset App State
        inventory_page.reset_app_state()
        print("[Q2] App State reset")

        # Add 3 items to cart
        inventory_page.add_first_n_items(3)
        cart_badge = page.locator(".shopping_cart_badge").text_content()
        print(f"[Q2] Cart badge count: {cart_badge}")
        assert cart_badge == "3", f"Expected 3 items in cart, got {cart_badge}"

        # Go to cart
        inventory_page.go_to_cart()
        assert "cart" in page.url

        # Verify cart items
        cart_items = cart_page.get_cart_items()
        print(f"[Q2] Cart items: {cart_items}")
        assert len(cart_items) == 3, f"Expected 3 cart items, got {len(cart_items)}"

        # Proceed to checkout & fill info
        cart_page.proceed_to_checkout()
        checkout_page.fill_customer_info("John", "Doe", "10001")

        # Verify product names & total on overview
        item_names = checkout_page.get_item_names()
        total = checkout_page.get_total()
        print(f"[Q2] Product names: {item_names}")
        print(f"[Q2] Total: {total}")
        assert len(item_names) == 3, f"Expected 3 products on checkout, got {len(item_names)}"
        assert "Total:" in total, f"Total price label not found: {total}"

        # Finish purchase
        checkout_page.finish_purchase()

        # Verify success message
        success_header = checkout_page.get_success_header()
        print(f"[Q2] Success message: {success_header}")
        assert "Thank you for your order" in success_header, (
            f"Success message not found: {success_header}"
        )

        # Reset App State again
        inventory_page.reset_app_state()
        print("[Q2] App State reset again")

        # Logout
        inventory_page.logout()
        print("[Q2] Logged out")
