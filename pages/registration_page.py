from playwright.sync_api import Playwright,Page

class RegistrationPage(Page):
    def __init__(self,page: Page):
        self.page = page
        self.first_name = page.get_by_placeholder("First Name")
        self.last_name = page.get_by_placeholder("Last Name")
        self.email = page.get_by_placeholder("E-Mail")
        self.telephone = page.get_by_placeholder("Telephone")
        self.password = page.locator("#input-password")
        self.confirm_password = page.get_by_placeholder("Password Confirm")

        #checkbox, button and radio buttons
        self.subscribe_yes = page.locator(".radio-inline:first-child")
        self.privacy_policy = page.locator('input[name="agree"]')
        self.continue_button = page.get_by_role("button",name="continue")

        self.msg_confirmation = page.locator('h1:has-text("Your Account Has Been Created!")')

        # Action methods
    def set_first_name(self,fname):
        self.first_name.fill(fname)
    def set_last_name(self,lname):
        self.last_name.fill(lname)
    def set_email(self,email):
        self.email.fill(email)
    def set_telephone(self,tel):
        self.telephone.fill(tel)
    def set_password(self,pwd):
        self.password.fill(pwd)
    def set_confirm_password(self,pwd):
        self.confirm_password.fill(pwd)
    def set_subscription(self):
        self.subscribe_yes.check()
    def set_privacy_policy(self):
        self.privacy_policy.check()
    def click_continue(self):
        self.continue_button.click()
    def get_confirmation_msg(self):
        return self.msg_confirmation


