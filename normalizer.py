raw_prices = [
    "1.19",
    "Prijs: € 1,19",
    "€ 2,50",
    "Prijs: € 0,99",
    "3.09",
    "€ 12,95",
    "€ 0,29",
    "€ 0,57"
]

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
    "0,5 l"
]

conversion_factors = {"g": 1, "kg": 1000, "mg":0.001, "l": 1000, "liter": 1000, "ml": 1, "stuks": 1}
standard_units = {"g": "g", "kg": "g", "liter": "ml", "ml": "ml", "stuks": "stuks", "mg": "g",
"l": "ml"}

def normalize_price(price):
    price = price.replace("Prijs: ", "")
    price = price.replace(",", ".")
    price = price.replace("€", "")
    price = price.replace(" ", "")
    price = round(float(price) * 100)
    return price

def normalize_size(size):
    size = size.lower()
    size = size.replace(",", ".")
    split_sizes = size.split()
    split_units = split_sizes[1]
    split_converted = float(split_sizes[0])
    sizes_normalized = {"quantity": split_converted, "unit": split_units}
    return sizes_normalized

def convert_size(size_normal):
    units = size_normal["unit"]
    quantity = size_normal["quantity"]
    factor = conversion_factors[units]
    converted_size = quantity * factor
    converted_units = standard_units[units]
    final_size = {"quantity": converted_size, "unit": converted_units}
    return final_size
        

prices = []
for price in raw_prices:
    price_normal = normalize_price(price)
    prices.append(price_normal)

sizes = []
for size in raw_sizes:
    size_normal = normalize_size(size)
    size_converted = convert_size(size_normal)
    sizes.append(size_converted)

print(sizes)


