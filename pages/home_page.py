# https://naveenautomationlabs.com/opencart/
from playwright.sync_api import Page

class HomePage:
    """
            Constructor to initialize the Playwright page object
            and define all necessary locators.
            """
    def __init__(self,page:Page):
        self.page = page
        self.my_account=page.locator("span:has-text('My Account')")
        self.register=page.get_by_role("link",name="Register")
        self.login = page.get_by_role("link",name="Login")#page.locator("a:has-text('Login')")
        self.txt_search_box = page.locator("input[placeholder='Search']")
        self.btn_search = page.locator("span button[class='btn btn-default btn-lg']")
        #self.link_shopping_cart = page.get_by_role("link",name = "Shopping Cart",exact=True)
        self.link_shopping_cart = page.locator("a span.hidden-xs.hidden-sm.hidden-md:has-text('Shopping Cart')")
        self.confirmation_message = page.locator("div.alert.alert-success.alert-dismissible")
    # Action method
    def click_my_account(self):
        try:
            self.my_account.click()
        except Exception as e:
            print(f" Exception while clicking 'My Account': {e}")
            raise
    def click_register_account(self):
        try:
            self.register.click()
        except Exception as e:
            print(f"Exception while clicking on register link:{e}")
            raise
    def click_login(self):
        try:
            self.login.click()
        except Exception as e:
            print(f"Exception while clicking on login link:{e}")
            raise
    def home_page_title(self):
        self.title = self.page.title()
        return self.title

    def enter_product(self,product_name):
        try:
            self.txt_search_box.fill(product_name)
        except Exception as e:
            print(f"Exception while entering product name in search box:{e}")
            raise

    def click_search(self):
        try:
            self.btn_search.click()
        except Exception as e:
            print(f"Exception while clicking on search button:{e}")
            raise

    def click_shopping_cart(self):
        """Click on the 'Shopping Cart' link."""
        try:
            self.link_shopping_cart.click()
        except Exception as e:
            print(f" Exception while clicking 'Shopping Cart' link: {e}")
            raise

    def get_confirmation_message(self):
        """
        Return the confirmation message element shown after adding to cart.
        Useful for validating success notifications.

        Example:
            expect(product_page.get_confirmation_message()).to_be_visible()
        """
        try:
            return self.confirmation_message
        except Exception as e:
            print(f"Confirmation message not found: {e}")
            return None