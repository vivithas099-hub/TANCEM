class LoginPage:

    def __init__(self, page):
        self.page = page

        self.username = page.locator("[id='username']")
        self.password = page.locator("[id='password']")
        self.login_button = page.locator("[id='kc-login']")

    def navigate(self, url):
        self.page.goto(url)

    def login(self, username, password):
        self.username.fill(username)
        self.password.fill(password)
        self.login_button.click()
        self.page.wait_for_load_state("networkidle")  # waits until network is fully idle
        self.page.pause