import requests
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright

def fetch_html(url):
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    response.encoding = "utf-8"
    return response.text

def parse_ah_products(response, store):
    ah_products = []
    soup = BeautifulSoup(response, "html.parser")
    for product in soup.select('[data-testid="product-card-vertical-container"]'):
        productnaam = product.select_one('[data-testid="product-card-text-container"] p')
        productprijs = product.select_one('[data-testid="product-card-current-price"]')
        productinhoud = product.select_one('[data-testid="product-card-price-description"]')
        ah_products.append({"store": store, 
                        "name": productnaam.get_text(strip=True), 
                        "price_raw": None if productprijs is None else productprijs.get_text(strip=True), 
                        "size_raw": None if productinhoud is None else productinhoud.get_text(strip=True)})
    return ah_products

def parse_categories(xml_data):
    categories = []
    soup = BeautifulSoup(xml_data, "xml")
    for category in soup.select("loc"):
        categories.append(category.get_text(strip=True))
    return categories

def parse_jumbo_products(html, store):
    jum_products = []
    soup = BeautifulSoup(html, "html.parser")
    for product in soup.select("div.product-card"):
        productID = product.get("data-product-id")
        productnaam = product.select_one("h3.jum-heading")
        productprijs = product.select_one(".current-price .screenreader-only")
        unit_price_raw = product.select_one("div.price-per-unit .screenreader-only")
        product_quantity = product.select_one('[data-testid="jum-card-subtitle"]')
        jum_products.append({"store": store, "productID": productID,
                         "name": productnaam.get_text(strip=True), 
                         "price_raw": None if productprijs is None else productprijs.get_text(strip=True), 
                         "unit_price_raw": None if unit_price_raw is None else unit_price_raw.get_text(strip=True),
                         "size_raw": None if product_quantity is None else product_quantity.get_text(strip=True)})
    return jum_products


# jum_source = "http://127.0.0.1:8000/jumbo.html"
# jum_html = fetch_html(jum_source)
# jum_products = parse_jumbo_products(jum_html, "Jumbo")
# print(jum_products)
# print(len(jum_products))



ah_source = "http://127.0.0.1:8000/ah.html"
ah_html = fetch_html(ah_source)
ah_products = parse_ah_products(ah_html, "Albert Heijn")

print(ah_products)


###xml

# source = "http://127.0.0.1:8000/categories.xml"
# xml_data = fetch_html(source)
# categories = parse_categories(xml_data)

# print(categories)
