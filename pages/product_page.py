from playwright.sync_api import Page,expect


class ProductPage:
    def __init__(self,page:Page):
        self.page = page
        self.qty_text = page.locator("#input-quantity")
        self.add_to_cart_btn = page.locator("button.btn.btn-primary.btn-lg.btn-block")
        self.confirmation_message = page.locator("div.alert.alert-success.alert-dismissible")
        self.item_btn = page.locator("span#cart-total")
        self.view_cart_link= page.locator('strong:has-text("View Cart")')
        self.checkout_link = page.locator('strong:has-text("Checkout")')

    def add_quantity(self,quantity):
        try:
            self.qty_text.fill("")  # Clear existing value
            self.qty_text.fill(quantity)
        except Exception as e:
            print(f"Exception occured while adding quantity:{e}")
            raise
    def click_add_to_cart(self):
        try:
            self.add_to_cart_btn.click()
        except Exception as e:
            print(f"Exception occured while clicking add to cart button:{e}")
            raise
    def get_confirmation_message(self):
        try:
            return self.confirmation_message
        except Exception as e:
            print(f"Exception occured while getting confirmation message:{e}")
            raise
    def click_item_btn(self):
        try:
            self.item_btn.click()
        except Exception as e:
            print(f"Exception occured while clicking item btn:{e}")
            raise
    def click_view_cart_link(self):
        try:
            self.view_cart_link.click()
        except Exception as e:
            print(f"Exception occured while clicking view cart link:{e}")
            raise
    def click_checkout_link(self):
        try:
            self.checkout_link.click()
        except Exception as e:
            print(f"Exception occured while clicking checkout link:{e}")
            raise

