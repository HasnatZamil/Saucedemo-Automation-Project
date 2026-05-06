class LoginPage:
    URL = "https://www.saucedemo.com/"

    def __init__(self, page):
        self.page = page

    def navigate(self):
        self.page.goto(self.URL)
        self.page.wait_for_load_state("networkidle")

    def login(self, username: str, password: str):
        self.page.fill("#user-name", username)
        self.page.fill("#password", password)
        self.page.click("#login-button")
        self.page.wait_for_timeout(800)

    def get_error_message(self) -> str:
        locator = self.page.locator("[data-test='error']")
        locator.wait_for(state="visible")
        return locator.text_content().strip()
