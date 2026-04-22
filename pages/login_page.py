
from playwright.sync_api import Playwright,Page

class LoginPage:
    def __init__(self,page:Page):
        self.page = page
        self.txt_email_address = page.locator('#input-email')
        self.txt_password = page.locator('#input-password')
        self.btn_login=page.locator("input[type='submit']")
        self.txt_error_message = page.locator("div.alert.alert-danger.alert-dismissible")
        self.title=page.locator("title:has-text('Account Login')")

    def set_email(self,email):
        try:
            self.txt_email_address.fill(email)
        except Exception as e:
            print(f"Exception while setting email:{e}")
            raise
    def set_password(self,password):
        try:
            self.txt_password.fill(str(password))
        except Exception as e:
            print(f"Exception while setting password:{e}")
            raise
    def click_login(self):
        try:
            self.btn_login.click()
        except Exception as e:
            print(f"Exception while clicking login button:{e}")
            raise
    def login_error_message(self):
        try:
            return self.txt_error_message
        except Exception as e:
            print(f"Exception while logging error message:{e}")
            return None
    def login(self,email,password):
        self.set_email(email)
        self.set_password(password)
        self.click_login()

    def get_login_error(self):
        """
        Return the error message element if login fails.
        Example use:
            error_text = login_page.get_login_error().inner_text()
        """
        try:
            return self.txt_error_message
        except Exception as e:
            print(f" Exception while fetching login error message: {e}")
            return None




