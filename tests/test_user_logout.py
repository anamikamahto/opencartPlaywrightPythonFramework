from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.my_account_page import MyAccountPage
from pages.logout_page import LogoutPage
from config import Config
from playwright.sync_api import expect

def test_user_logout(page):
    home_page = HomePage(page)
    login_page = LoginPage(page)
    my_account_page = MyAccountPage(page)
    logout_page = LogoutPage(page)
    home_page.click_my_account()
    home_page.click_login()
    login_page.login(Config.email2, Config.password)
    expect(my_account_page.get_my_account_page_heading()).to_be_visible(timeout=3000)
    logout_page = my_account_page.click_logout()
    expect(logout_page.get_continue_button()).to_be_visible(timeout=3000)
    logout_page.click_continue()
    expect(page).to_have_title("Your Store")