products = [{"name": "Halfvolle melk", 
           "store": "Jumbo", 
           "price_cents": 109,
           "quantity": 800,
           "unit": "ml"
}, 
           
           {"name": "Halfvolle melk", 
           "store": "Plus", 
           "price_cents": 119,
           "quantity": 1500,
           "unit": "ml"
}, 
           
           {"name": "Halfvolle melk", 
           "store": "Albert Heijn", 
           "price_cents": 115,
           "quantity": 1000,
           "unit": "ml"
}, 
           
           {"name": "Halfvolle melk", 
           "store": "coop", 
           "price_cents": 200,
           "quantity": 2000,
           "unit": "ml"
},           {"name": "Halfvolle melk", 
           "store": "Limbo", 
           "price_cents": 200,
           "quantity": 0,
           "unit": "ml"
}
]
    
        

    
def calculate_unit_price(price_cents, quantity):
    if quantity <= 0:
        return None   
    
    unit_price = (price_cents / quantity * 1000) / 100
    return unit_price
        
for product in products:
    result = calculate_unit_price(product["price_cents"], product["quantity"])
    if result is None:
        print("Geen inhoud bekend bij: " + product["store"])  
    else:
        print(f"Prijs per liter is bij {product['store']} €{result:.2f}")
    