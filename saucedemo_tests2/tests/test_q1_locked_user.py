"""
Q1 [Mark 20]
Login with locked_out_user and verify the error message.
"""

import pytest
from pages.login_page import LoginPage


class TestLockedOutUser:

    def test_locked_out_user_shows_error(self, page):
        login_page = LoginPage(page)

        # Navigate to site
        login_page.navigate()

        # Login with locked_out_user
        login_page.login("locked_out_user", "secret_sauce")

        # Verify error message
        error_msg = login_page.get_error_message()
        print(f"\n[Q1] Error message: {error_msg}")

        assert "Sorry, this user has been locked out" in error_msg, (
            f"Expected locked-out error, got: {error_msg}"
        )
