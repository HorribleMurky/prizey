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
raw_products = [
    {"name": "Volle yoghurt", "store": "Oefenwinkel A", "product_id": "A-001", "price_raw": "€ 1,99", "size_raw": "500 g"},
    {"name": "Volle yoghurt", "store": "Oefenwinkel B", "product_id": "B-001", "price_raw": "Prijs: € 3,49", "size_raw": "1 kg"},
    {"name": "Halfvolle melk", "store": "Oefenwinkel A", "product_id": "A-002", "price_raw": "1.19", "size_raw": "1 liter"},
    {"name": "Eieren", "store": "Oefenwinkel B", "product_id": "B-002", "price_raw": "€ 2,40", "size_raw": "6 stuks"},
    {"name": "Bloem", "store": "Oefenwinkel A", "product_id": "A-003", "price_raw": None, "size_raw": "500 g"},
    {"name": "Prei", "store": "Oefenwinkel B", "product_id": "B-003", "price_raw": "0.65", "size_raw": "per stuk"},
    {"name": "Dozen thee", "store": "Oefenwinkel A", "product_id": "A-004", "price_raw": "5.00", "size_raw": "5 dozen"},
    {"name": "Komkommer", "store": "Oefenwinkel B", "product_id": "B-004", "price_raw": None, "size_raw": None},
    {"name": "Havermout", "price_raw": "1.99", "size_raw": "500"}
]

comparison_units = {"g":"kg",
                    "ml":"liter",
                    "stuks":"stuk"
                    }
comparison_factor = {"g":1000,
                    "ml":1000,
                    "stuks":1
                    }


conversion_factors = {"g": 1, "kg": 1000, "mg":0.001, "l": 1000, "liter": 1000, "ml": 1,}
standard_units = {"g": "g", "kg": "g", "liter": "ml", "ml": "ml", "mg": "g",
"l": "ml"}

price_validation_tests = [
    "€ 1,99",
    "Prijs: € 2,49",
    "1.19",
    "€ 0,00",
    "2 voor € 3,99",
    "Product 123",
    "-1,50",
    "Prijs onbekend",
    None
]

# converts price to price in cents
def normalize_price(price):
    try:
        price = re.sub(r'[^\s?\d+,\.]', "", price or "")
        price = price.replace(",", ".")
        price = round(float(price) * 100)
        if price >= 0:
            return {"price_cents":price}
        else:
            return {"price_cents": None}
    except (AttributeError, ValueError):
        return {"price_cents": None}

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
    return {"quantity": None, "unit": None}
                                
# Normalizes units to g or ML if possible.
def convert_size(size_normal):
    try:
        units = size_normal["unit"]
        quantity = size_normal["quantity"]
        factor = conversion_factors.get(units, 1)
        converted_size = quantity * factor
        converted_units = standard_units.get(units, units)
        final_size = {"quantity": converted_size, "unit": converted_units}
    except (AttributeError, ValueError, KeyError):
        return {
        "quantity": None,
        "unit": None
        }
    return final_size

#Calculate price per unit for product. per 1000ml (1L) or 1000g (1kg)
def calculate_unit_price(price_cents, size, unit):
    if (size is not None and 
    price_cents is not None and
    unit is not None and 
    size > 0 and 
    price_cents >= 0):      
        price_unit = price_cents / size
        factor = comparison_factor.get(unit, 1)
        price_per_unit = round(price_unit * factor)
        unit_converted = comparison_units.get(unit, unit)
        conversion = {"price_per_unit":price_per_unit, 
                        "comparison_unit": unit_converted}
        return conversion

    else:
        return {"price_per_unit": None, "comparison_unit": None}
    
def normalize_product(raw_product):
    size_normal = normalize_size(raw_product['size_raw'])
    product_full = {"name": raw_product.get("name"), 
                    "store": raw_product.get("store"), 
                    "product_id": raw_product.get("product_id"), 
                    "price_cents" :None,
                    "quantity":size_normal.get("quantity"), 
                    "unit": size_normal.get("unit"), 
                    "price_per_unit": None,
                    "comparison_unit": None}
    if product_full['quantity'] is not None:
        product_full.update(convert_size(product_full))
    product_full.update(normalize_price(raw_product['price_raw']))
    product_full.update(calculate_unit_price(product_full["price_cents"], product_full['quantity'], product_full['unit']))
    return product_full
    
    
test = []
for price in price_validation_tests:
    prizes = normalize_price(price)
    test.append(prizes)




# final_product = []
# for products in raw_products:
#     full_product = normalize_product(products)
#     final_product.append(full_product)
    
for things in test:
    print(things)


