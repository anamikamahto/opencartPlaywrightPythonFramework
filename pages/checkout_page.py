from playwright.sync_api import Page


class CheckoutPage:
    def __init__(self, page:Page):
        self.page = page
        #tbody tr td:nth-child(6)
