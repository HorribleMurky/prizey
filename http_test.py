import requests

response = requests.get("http://127.0.0.1:8000/shop.html", timeout=10)
print(response.status_code)
print(response.headers.get("Content-Type"))
print(response.text[:200])