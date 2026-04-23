from playwright.sync_api import Page, expect
from config import Config

class SearchResultPage:
    def __init__(self,page: Page):
        self.page = page
        self.search_page_header = page.locator("#content h1", has_text="Search -")
        #self.search_page_header = page.locator("#content h1:has-text('Search - ')")
        #self.searched_products = page.locator("h4 > a") # this locator just has list of products name
        self.searched_products = page.locator("div.product-thumb div div h4 a")
        self.searched_products_add_to_cart = page.locator("div.product-thumb")
        self.searched_products_not_found = page.locator("div p:has-text('There is no product "
                                                        "that matches the search criteria.')")

    def is_product_exist(self,product_name):
        try:
            product=self.searched_products.filter(has_text=product_name).first

            if product.count()>0:
                return product
            else:
                return None
        except Exception as e:
            print(f"Exception while checking product existence: {e}")
            raise
    def select_product(self,product_name):
        try:
            product=self.searched_products.filter(has_text=product_name).first
            #if product.count()>0:
            if product.is_visible():
                product.click()
            print(f"Product '{product_name}' not found in search results.")
            return None
        except Exception as e:
            print(f"Exception while selecting product: {e}")
            raise

    def get_product_count(self):
        """
        Returns the products found in the search results.

        :return: All the products found
        """
        try:
            return self.searched_products
        except Exception as e:
            print(f"Error while getting product count: {e}")
            return None

    def product_not_found(self,product_name):
        try:
            return self.searched_products_not_found
        except Exception as e:
            print(f"Exception while searching product: {e}")
            raise

    # def add_products_to_cart(self, product_names: list):
    #     for product_name in product_names:
    #         # Find product dynamically each time (IMPORTANT)
    #         self.searched_products = self.page.locator("div.product-layout").filter(
    #             has_text=product_name
    #         )
    #
    #         print(f"Adding product: {product_name}")
    #
    #         # Click Add to Cart
    #         self.searched_products.locator("button:has-text('Add to Cart')").click()
    #
    #         # Wait for success message (VERY IMPORTANT)
    #         expect(self.page.locator(".alert-success")).to_be_visible()
    #
    #         # Optional: validate message text
    #         expect(self.page.locator(".alert-success")).to_contain_text("Success")

    def add_products_to_cart(self, product_names: list):
        added = []

        for i in range(self.searched_products_add_to_cart.count()):
            product = self.searched_products_add_to_cart.nth(i)
            name = product.locator(".caption a").inner_text().strip()

            if name in product_names:
                product.locator("button:has-text('Add to Cart')").click()
                added.append(name)

        return added
