import requests
from bs4 import BeautifulSoup


"""

def fetch_html(url):
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.text


def parse_products(response, store):
    products = []
    soup = BeautifulSoup(response, "html.parser")
    for product in soup.select("div.product"):
        productnaam = product.select_one("h2.product-name")
        productprijs = product.select_one("span.product-price")
        productinhoud = product.select_one("span.product-size")
        products.append({"store": store, 
                        "name": productnaam.get_text(strip=True), 
                        "price_raw": None if productprijs is None else productprijs.get_text(strip=True), 
                        "size_raw": None if productinhoud is None else productinhoud.get_text(strip=True)})
    return products

source = "http://127.0.0.1:8000/shop.html"
input = fetch_html(source)
products = parse_products(input, "Oefenwinkel")


print(products)



"""

def fetch_html(url):
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.text


def parse_products(response, store):
    products = []
    soup = BeautifulSoup(response, "html.parser")
    for product in soup.select('[data-testid="product-card-vertical-container"]'):
        productnaam = product.select_one('[data-testid="product-card-text-container"] p')
        productprijs = product.select_one('[data-testid="product-card-current-price"]')
        productinhoud = product.select_one('[data-testid="product-card-price-description"]')
        products.append({"store": store, 
                        "name": productnaam.get_text(strip=True), 
                        "price_raw": None if productprijs is None else productprijs.get_text(strip=True), 
                        "size_raw": None if productinhoud is None else productinhoud.get_text(strip=True)})
    return products

source = "http://127.0.0.1:8000/ah.html"
input = fetch_html(source)
products = parse_products(input, "Albert Heijn")


print(products)
