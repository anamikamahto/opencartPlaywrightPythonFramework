from pages.home_page import HomePage
from pages.search_result_page import SearchResultPage
from pages.login_page import LoginPage
#from tests.test_login import test_valid_Login
from config import Config
from playwright.sync_api import expect

def test_product_search(page):
    home_page = HomePage(page)
    search_page = SearchResultPage(page)
    home_page.enter_product(Config.product_name.lower())
    home_page.click_search()
    product_found=search_page.get_product_count().all_text_contents()
    print(product_found)
    print(f"type(product_found): {type(product_found)}")
    for product in product_found:
        print(f"product found: {product}")
    expect(search_page.search_page_header).to_be_visible(timeout=3000)
    expect(search_page.is_product_exist(Config.product_name)).to_be_visible(timeout=3000)

def test_searched_products_not_found(page):
    home_page = HomePage(page)
    search_page = SearchResultPage(page)
    home_page.enter_product(Config.product_name_not_found.lower())
    home_page.click_search()
    product_not_found = search_page.searched_products_not_found
    expect(product_not_found).to_be_visible(timeout=3000)
    page.wait_for_timeout(4000)

