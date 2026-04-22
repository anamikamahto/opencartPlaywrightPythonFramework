from os import remove

from playwright.sync_api import Page, expect


class ShoppingCartPage:
    def __init__(self, page:Page):
        self.page = page
        self.products_name_in_cart = page.locator("table.table.table-bordered tbody "
                                                  "tr td:nth-child(2) a")
        self.label_total_price = page.locator("div#content div div table tbody "
                                              "tr:nth-child(4) td:last-child")
        self.btn_checkout = page.get_by_role("link",name="Checkout")
        self.cart_is_empty_msg = page.locator("div#content p:has-text('Your shopping cart is empty!")
        #self.remove_product_btns = page.locator("table tbody tr td:nth-child(4) button:last-child")
        self.remove_product_btns_visible = page.locator("button[onclick*='cart.remove']:visible")
        self.remove_product_btns = page.locator("button[onclick*='cart.remove']")
        self.row = page.locator("table tbody tr")

        #div#content p

    def get_total_price(self):
        try:
            return self.label_total_price
        except Exception as e:
            print(f"Unable to retrieve total price: {e}")
            return None
    def click_checkout(self):
        try:
            self.btn_checkout.click()
        except Exception as e:
            print(f"Error occured while clicking checkout: {e}")
            raise
    def get_product_names(self):
        try:
            return self.products_name_in_cart
        except Exception as e:
            print(f"Unable to retrieve product names: {e}")
            raise

    def remove_all_products1(self):
        while True:
            remove_buttons = self.page.locator("button[onclick*='cart.remove']:visible")

            count = remove_buttons.count()
            print(f"Visible remove buttons: {count}")

            if count == 0:
                break

            # Click first visible remove button
            remove_buttons.first.click()

            # Wait for row to be removed (better than networkidle)
            self.page.wait_for_timeout(1000)

    def remove_all_products(self):
        while self.remove_product_btns_visible.count() > 0:
            print(self.remove_product_btns_visible.count())
            self.remove_product_btns_visible.first.click()
            self.page.wait_for_timeout(1000)