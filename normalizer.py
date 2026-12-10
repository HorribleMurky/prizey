import re

#test data
raw_prices = [
    "1.19",
    "Prijs: € 1,19",
    "€ 2,50",
    "Prijs: € 0,99",
    "3.09",
    "€ 12,95",
    "€ 0,29",
    "€ 0,57",
    None,
    "",
    "   ",
    "Prijs onbekend"
]

# test data
raw_sizes = [
    "500 g",
    "1 kg",
    "300 G",
    "1 liter",
    "750 ml",
    "1,5 liter",
    "2 stuks",
    "0.5 kg",
    "500 mg",
    "2 l",
    "250 mg",
    "0,5 l",
    None,
    "",
    "   ",
    "500",
    "per stuk",
    "4 pers | 25 min",
    "5 dozen"
]

# test data
unit_price_tests = [
    {"name": "Volle yoghurt", "price_raw": "€ 1,99", "size_raw": "500 g"},
    {"name": "Pasta", "price_raw": "Prijs: € 2,49", "size_raw": "750 g"},
    {"name": "Halfvolle melk", "price_raw": "1.19", "size_raw": "1 liter"},
    {"name": "Sinaasappelsap", "price_raw": "€ 2,99", "size_raw": "1,5 liter"},
    {"name": "Eieren", "price_raw": "2.40", "size_raw": "6 stuks"},
    {"name": "Dozen thee", "price_raw": "€ 5,00", "size_raw": "5 dozen"},
    {"name": "Rijst", "price_raw": "1.99", "size_raw": "0 g"},
    {"name": "Aardappelen", "price_raw": "1.99", "size_raw": "kg"},
    {"name": "Bloem", "price_raw": None, "size_raw": "500 g"},
    {"name": "Suiker", "price_raw": "1.99", "size_raw": "-500 g"},
    {"name": "Havermout", "price_raw": "1.99", "size_raw": "500"},
    {"name": "Komkommer", "price_raw": None, "size_raw": None}
]


conversion_factors = {"g": 1, "kg": 1000, "mg":0.001, "l": 1000, "liter": 1000, "ml": 1,}
standard_units = {"g": "g", "kg": "g", "liter": "ml", "ml": "ml", "mg": "g",
"l": "ml"}

# converts price to price in cents
def normalize_price(price):
    try:
        price = re.sub(r'[^\d,\.]', "", price or "")
        price = price.replace(",", ".")
        price = round(float(price) * 100)
        if price > 0:
            return price
        else:
            return None
    except (AttributeError, ValueError):
        return None

# splits unit numbers from unit names
def normalize_size(size):
    try:
        size = size.lower().replace(",", ".")
        if (re.fullmatch(r'^(\d+[.]?\d*)\s*([a-z]+)$', size) or 
            re.fullmatch(r'([a-z]+(?:\s+[a-z]+)*)$', size) or 
            re.fullmatch(r'^(\d+[.]?\d*)$', size)):
            split_sizes = re.search(r'(\d+[.]?\d*)', size)
            split_units = re.search(r'([a-z]+)(?=[^a-z]*$)', size)
            quantity = float(split_sizes.group(1)) if split_sizes else None 
            units = split_units.group(1) if split_units else None
            return {
                "quantity": quantity,
                "unit": units } 
    except (AttributeError, ValueError):
        return {"quantity": None, "unit": None}
                                
# Normalizes units to G or ML if possible.
def convert_size(size_normal):
    try:
        units = size_normal["unit"]
        quantity = size_normal["quantity"]
        factor = conversion_factors.get(units, 1)
        converted_size = quantity * factor
        converted_units = standard_units.get(units, units)
        final_size = {"quantity": converted_size, "unit": converted_units}
    except (AttributeError, ValueError, KeyError):
        return {"quantity": None, "unit": None}
    return final_size

#Calculate price per unit for product. per 1000ml (1L) or 1000g (1kg)
def calculate_unit_price(price_cents, size, unit):
    try:
        if (size is not None and 
        price_cents is not None and 
        size is not None and 
        size > 0 and
        unit  in ("g", "ml")):
            price_per_unit = round(price_cents / size * 1000)
            return price_per_unit
        elif (size is not None and 
        price_cents is not None and 
        size is not None and 
        size > 0):
            price_per_unit = round(price_cents / size)
            return price_per_unit
        else:
            return None
    except:
        return None
        

sizes = []
normal_products = []
product_normal = []
prices = []


for product in unit_price_tests:
    size_normal = normalize_size(product['size_raw'])
    # print(size_normal)
    if size_normal is not None and size_normal['quantity'] is not None:
        size_converted = convert_size(size_normal)
    elif size_normal is not None and size_normal['quantity'] is None:
        size_converted = size_normal
    else:
        size_converted = {"quantity": None, "unit": None}
    price_normal = normalize_price(product['price_raw'])
    product_name = product['name']
    if (price_normal is not None 
    or size_converted['quantity'] is not None 
    or size_converted['unit'] is not None):
        product_normalized = {"name": product_name,
                              "price_cents": price_normal, 
                              "quantity": size_converted["quantity"], 
                              "unit": size_converted["unit"]}
        normal_products.append(product_normalized)
    

# for object in normal_products:
#     print(object)

price_per_unit = []
for products in normal_products:
    unit_pice = calculate_unit_price(products["price_cents"], products['quantity'],products['unit'])
    unit_ad = products['unit']
    product_name = products["name"]
    product_full = {"name": product_name, "price_per_unit": unit_pice, "unit": unit_ad}
    price_per_unit.append(product_full)
    

for output in price_per_unit:
    print(output)

