import pytest
from playwright.sync_api import expect
from pages.home_page import HomePage
from pages.registration_page import RegistrationPage
from utils.random_data_util import RandomDataUtil
@pytest.mark.sanity
@pytest.mark.regression
def test_user_registeration(page):
    home_page = HomePage(page)
    random_data_util = RandomDataUtil()
    registration_page = RegistrationPage(page)
    home_page.click_my_account()
    home_page.click_register_account()
    first_name=random_data_util.get_first_name()
    last_name=random_data_util.get_last_name()
    email=random_data_util.get_email()
    telephone=random_data_util.get_phone_number()
    password=random_data_util.get_password()
    # start filling the form
    registration_page.set_first_name(first_name)
    registration_page.set_last_name(last_name)
    registration_page.set_email(email)
    registration_page.set_telephone(telephone)
    registration_page.set_password(password)
    registration_page.set_confirm_password(password)
    registration_page.set_subscription()
    registration_page.set_privacy_policy()
    registration_page.click_continue()
    confirmation_msg=registration_page.get_confirmation_msg()
    expect(confirmation_msg).to_have_text("Your Account Has Been Created!")

