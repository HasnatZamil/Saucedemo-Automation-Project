

import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


class TestPerformanceGlitchUserPurchase:

    def test_performance_glitch_user_za_filter_purchase(self, page):
        login_page = LoginPage(page)
        inventory_page = InventoryPage(page)
        cart_page = CartPage(page)
        checkout_page = CheckoutPage(page)

        # Login
        login_page.navigate()
        login_page.login("performance_glitch_user", "secret_sauce")
        page.wait_for_url("**/inventory.html", timeout=15000)
        assert "inventory" in page.url, "Login failed – not on inventory page"
        print("\n[Q3] Logged in as performance_glitch_user")

        # Reset App State
        inventory_page.reset_app_state()
        print("[Q3] App State reset")

        # Filter Z to A
        inventory_page.sort_products("za")
        first_item_name = inventory_page.get_first_item_name()
        print(f"[Q3] First item after Z-to-A sort: {first_item_name}")

        # Add first item to cart
        inventory_page.add_first_item()
        cart_badge = page.locator(".shopping_cart_badge").text_content()
        assert cart_badge == "1", f"Expected 1 item in cart, got {cart_badge}"
        print(f"[Q3] Added '{first_item_name}' to cart")

        # Go to cart
        inventory_page.go_to_cart()
        assert "cart" in page.url

        # Verify cart item
        cart_items = cart_page.get_cart_items()
        print(f"[Q3] Cart items: {cart_items}")
        assert len(cart_items) == 1, f"Expected 1 item in cart, got {len(cart_items)}"
        assert cart_items[0]["name"] == first_item_name, (
            f"Cart item mismatch. Expected '{first_item_name}', got '{cart_items[0]['name']}'"
        )

        # Proceed to checkout & fill info
        cart_page.proceed_to_checkout()
        checkout_page.fill_customer_info("Jane", "Smith", "20002")

        # Verify product names & total on overview
        item_names = checkout_page.get_item_names()
        item_prices = checkout_page.get_item_prices()
        total = checkout_page.get_total()
        print(f"[Q3] Product names on checkout: {item_names}")
        print(f"[Q3] Item prices: {item_prices}")
        print(f"[Q3] Total: {total}")
        assert first_item_name in item_names, (
            f"Expected '{first_item_name}' on checkout page, found: {item_names}"
        )
        assert "Total:" in total, f"Total label not found: {total}"

        # Finish purchase
        checkout_page.finish_purchase()

        # Verify success message
        success_header = checkout_page.get_success_header()
        print(f"[Q3] Success message: {success_header}")
        assert "Thank you for your order" in success_header, (
            f"Success message not found: {success_header}"
        )

        # Reset App State again
        inventory_page.reset_app_state()
        print("[Q3] App State reset again")

        # Logout
        inventory_page.logout()
        print("[Q3] Logged out")
