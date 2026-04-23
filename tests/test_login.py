import time

import pytest

from pages.my_account_page import MyAccountPage
from pages.home_page import HomePage
from pages.login_page import LoginPage
from config import Config
from playwright.sync_api import expect

@pytest.mark.regression
def test_invalidLogin(page):
    home_page = HomePage(page)
    login_page = LoginPage(page)
    home_page.click_my_account()
    home_page.click_login()
    login_page.set_email(Config.invalid_email)
    login_page.set_password(Config.invalid_password)
    login_page.click_login()
    expect(login_page.login_error_message()).to_be_visible(timeout=3000)
    expect(page).to_have_title("Account Login")


def test_valid_Login(page):
    home_page = HomePage(page)
    login_page = LoginPage(page)
    my_account_page=MyAccountPage(page)
    home_page.click_my_account()
    home_page.click_login()
    login_page.set_email(Config.email2)
    login_page.set_password(Config.password)
    login_page.click_login()
    page.wait_for_timeout(3000)

    expect(my_account_page.get_my_account_page_heading()).to_be_visible(timeout=3000)


