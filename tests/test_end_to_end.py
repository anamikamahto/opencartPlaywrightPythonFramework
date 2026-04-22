#table.table.table-bordered tbody tr td:nth-child(2) a
from playwright.sync_api import expect

from pages.home_page import HomePage
from pages.registration_page import RegistrationPage
from pages.login_page import LoginPage
from pages.search_result_page import SearchResultPage
from pages.product_page import ProductPage
from pages.my_account_page import MyAccountPage
from pages.shopping_cart_page import ShoppingCartPage
from pages.logout_page import LogoutPage
from config import Config
from utils.random_data_util import RandomDataUtil

def test_end_to_end(page):
    home_page = HomePage(page)
    registration_page = RegistrationPage(page)
    login_page = LoginPage(page)
    search_page = SearchResultPage(page)
    my_account_page = MyAccountPage(page)
    shopping_cart_page = ShoppingCartPage(page)
    logout_page = LogoutPage(page)
    product_page = ProductPage(page)

    #1.Create new account by doing registration
    home_page.click_my_account()
    home_page.click_register_account()
    random_data = RandomDataUtil()

    first_name = random_data.get_first_name()
    last_name = random_data.get_last_name()
    email = random_data.get_email()
    phone = random_data.get_phone_number()
    password = random_data.get_password()

    registration_page.set_first_name(first_name)
    registration_page.set_last_name(last_name)
    registration_page.set_email(email)
    registration_page.set_telephone(phone)
    registration_page.set_password(password)
    registration_page.set_confirm_password(password)
    registration_page.set_privacy_policy()
    registration_page.click_continue()
    expect(registration_page.get_confirmation_msg()).to_contain_text("Your Account Has Been Created!")
    expect(page).to_have_title("Your Account Has Been Created!")
    print("✅ Registration completed successfully!")
    #2.Logout from the account
    my_account_page.click_logout()
    expect(logout_page.get_logout_message()).to_be_visible(timeout=3000)
    logout_page.click_continue()
    expect(page).to_have_title("Your Store")
    print("✅ Logout completed successfully!")

    #3.Login the account
    home_page.click_my_account()
    home_page.click_login()
    login_page.login(Config.email2, Config.password)
    print("✅ Login completed successfully!")

    #4.Search the product and add it to the cart
    home_page.enter_product(Config.product_name)
    home_page.click_search()
    search_page.add_products_to_cart(Config.product_names)
    expect(home_page.get_confirmation_message()).to_be_visible(timeout=3000)
    page.wait_for_timeout(4000)
    print("✅ Product added to cart successfully!")

    # 5. Validate the name of the added products in the shopping cart
    home_page.click_shopping_cart()
    products = shopping_cart_page.get_product_names().all_inner_texts()
    print(products)
    assert sorted(products) == sorted(Config.product_names)
    print("✅ Shopping cart verification completed!")

    # remove the product from the shopping cart
    shopping_cart_page.remove_all_products()
    print("✅ Products removed from cart successfully!")
    page.wait_for_timeout(10000)








