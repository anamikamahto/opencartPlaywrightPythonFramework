from pages.product_page import ProductPage
from pages.home_page import HomePage
from pages.search_result_page import SearchResultPage
from playwright.sync_api import Playwright,expect
import pytest
from config import Config

def test_add_product_to_cart(page):
    home_page = HomePage(page)
    search_page = SearchResultPage(page)
    product_page = ProductPage(page)
    home_page.enter_product(Config.product_name)
    home_page.click_search()
    search_page.select_product(Config.product_name)
    product_page.add_quantity(Config.product_quantity)
    product_page.click_add_to_cart()
    expect(product_page.get_confirmation_message()).to_be_visible(timeout=3000)
    product_page.click_item_btn()



