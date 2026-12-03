from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeoutError



def fetch_dynamic_html(source, proloc, wantheadless=True):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=wantheadless)
        try:
            page = browser.new_page()
            page.goto(source)
            page.locator(proloc).first.wait_for(timeout=5000)
            html = page.content()
            return html
        except PlaywrightTimeoutError as error:
            print(error)
            return None
        finally:
            browser.close()

def parse_products(response, store, proloc):
    products = []
    soup = BeautifulSoup(response, "html.parser")
    for product in soup.select(proloc):
        productnaam = product.select_one('h2')
        productprijs = product.select_one('[class="price"]')
        productinhoud = product.select_one('[class="size"]')
        # products.append({"store": store, 
        #                 "name": productnaam, 
        #                 "price_raw": productprijs, 
        #                 "size_raw": productinhoud})
        products.append({"store": store, 
                        "name": productnaam.get_text(strip=True), 
                        "price_raw": None if productprijs is None else productprijs.get_text(strip=True), 
                        "size_raw": None if productinhoud is None else productinhoud.get_text(strip=True)})
    return products
        
source = "http://127.0.0.1:8000/dynamic.html"
locator = "div.product"
headYN = input("Headless mode Y/N?: ").lower()
headless = True

if headYN == "y":
    headless = True

elif headYN == "n":
    headless = False

elif headYN != "y" and headYN != "n":
    print("invalid input")
    exit()


html = fetch_dynamic_html(source, locator, headless)
if html is not None:
    products = parse_products(html, "oefenshop", locator)
    print(products)
    print(len(products))

