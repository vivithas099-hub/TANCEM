from pages.login_page import LoginPage
def test_login(page):

    login = LoginPage(page)

    login.navigate("https://erp.tancem.org")
    # page.pause()

    login.login("admin@tn.gov.in", "Tancem@123")


    # Example validation
    page.wait_for_url("https://erp.tancem.org/#/workFlow")
    page.wait_for_timeout(5000) 

