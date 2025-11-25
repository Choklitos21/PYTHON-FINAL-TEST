# Import liberies to use os (opertive system) and json to save all the info and not lose it
import os
import json
# Libreary to get the current time and date
import datetime
# Import "searchProduct" from inventory.py to not repeat code
from inventory import searchProduct

# Functions that creates a new sale history changing the current stock for the product selected
def newSale():
    
    while True:
        try:
            seller = str(input("Whats the client name for this sale: ")).lower()
            if not seller.isalnum():
                print("Product name can only be letters, try again")
                continue
            break
        except (ValueError, KeyboardInterrupt):
            print("Entry not valid, please use only leters")
    
    while True:
        try:
            productName = str(input("Whats the product name?: ")).lower()
            if not productName.isalnum():
                print("Product name can only be letters, try again")
                continue
            break
        except (ValueError, KeyboardInterrupt):
            print("Entry not valid, please use only leters")
            
    product = searchProduct(productName)
    
    if not product:
        print("\n********** UNABLE TO CREATE SALE **********")
        return False
    
    if product["stock"] <= 0:
        print("Theres no stock for this item, chose other one or update this product stock")
        return False
    
    
    print("""
          ********** DISCOUNT INFO **********
          If you buy more than 10 units you will get 10% discount
          OR
          If your total sale is more than $100.00 you get 15% discount
          ¡IMPORTANT!
          You can only get one of them, if your sale is more than $100.00 and more
          than 10 units, only the 15% discount will count
          """)
            
    while True:
        try:
            saleUnits = int(input("How many units will be sold?: "))
            if not saleUnits:
                print("Product stock can only be numbers and cannot be a fraction, try again")
                continue
            elif saleUnits <= 0:
                print("Stock has to be more than 0 and cannot be fraction, try again")
                continue
            elif saleUnits > product["stock"]:
                print("That amount is more than the current stock of the product, use the same or a lower amount than the current stock")
                continue
            break
        except (ValueError, KeyboardInterrupt):
            print("Entry not valid, please use only numbers") 
            continue  
            
    totalAmount = saleUnits * product["price"]
    discount = 0
    if totalAmount > 100:
        discount = 0.15
    elif saleUnits > 10:
        discount = 0.10
            
    if os.path.getsize("sales.json") == 0:
        salesSaved = []
    else:
        with open("sales.json", 'r', encoding="utf-8") as old_json:
            salesSaved = json.load(old_json)
            
    salesSaved.append({
        "client": seller,
        "product": {
            "name": product["name"],
            "autor": product["autor"],
            "category": product["category"],
            "price": product["price"]
        },
        "unitsSold": saleUnits,
        "date": datetime.datetime.now().strftime("%c"),
        "discount": f"{discount * 100}%",
        "totalSale": (totalAmount - (totalAmount * discount)) if discount != 0 else totalAmount
    })
    
    with open("sales.json", "w", encoding="utf-8") as new_json:
            json.dump(salesSaved, new_json, indent=4)
        
    with open("inventory.json", 'r', encoding="utf-8") as old_json:
        inventorySaved = json.load(old_json)
    
    inventorySaved[inventorySaved.index(product)]["stock"] -= saleUnits
    
    with open("inventory.json", "w", encoding="utf-8") as new_json:
            json.dump(inventorySaved, new_json, indent=4)
            
    print(f"""
        ************ SALE CREATED ************
        Client: {seller}
        Product:
            Name: {product["name"]}
            Autor: {product["autor"]}
            Category: {product["category"]}
            Price: {product["price"]:.2f}
        Units sold: {saleUnits}
        Date": {datetime.datetime.now().strftime("%c")}
        Discount: {discount*100}%
        Total sale: ${(totalAmount - (totalAmount * discount)):.2f}
          """)
            
# Functions that shows all the sales saved until now
def showSales():
    if os.path.getsize("sales.json") == 0:
        print("No sales saved yet, create one before using this option")
        return False
    else:
        with open("sales.json", 'r', encoding="utf-8") as old_json:
            salesSaved = json.load(old_json)
            
    count = 1
    for i in salesSaved:
        print(f"""
            ************* SALE #{count} *************
            Client: {i["client"].capitalize()}
            Product:
                   - Name: {i["product"]["name"].capitalize()}
                   - Autor: {i["product"]["autor"].capitalize()}
                   - Category: {i["product"]["category"].capitalize()}
                   - Price: {i["product"]["price"]}
            Units sold: {i["unitsSold"]}
            Date: {i["date"]}
            Discount: {i["discount"]}%
            Total sale: ${i["totalSale"]:.2f}
            """)
        count += 1 

# Functions that shows # of sales by Autor
def allSalesByAutor():
    if os.path.getsize("sales.json") == 0:
        print("No sales saved yet, create one before using this option")
        return False
    else:
        with open("sales.json", 'r', encoding="utf-8") as old_json:
            salesSaved = json.load(old_json)
    
    autors = {}
    for i in salesSaved:
        if i["product"]["autor"] in autors:
            autors[i["product"]["autor"]] += 1
            continue
        else: 
            autors[i["product"]["autor"]] = 0
            
    text = f"\n************ TOTAL SALES BY AUTOR ************\n"
    for j in autors:
        text += f"|-Autor: {j.capitalize()}\n|-Total sales: {autors[j]}\n--------------------------\n"
        
    print(text)
    
# Functions that shows top 3 products sold
def top3ProductsSold():
    if os.path.getsize("sales.json") == 0:
        print("No sales saved yet, create one before using this option")
        return False
    else:
        with open("sales.json", 'r', encoding="utf-8") as old_json:
            salesSaved = json.load(old_json)
    
    topProducts = {}
    for i in salesSaved:
        if i["product"]["name"] in topProducts:
            topProducts[i["product"]["name"]]+= 1
            continue
        else: 
            topProducts[i["product"]["name"]] = 1
    
    newList = sorted(topProducts.values(), reverse=True)
    newList = newList[:3]
    print(newList)
    
    print("""
          \n************* TOP 3 PRODUCTS SOLD *************
          """)
    index = 0
    for j in newList:
        for key, value in topProducts.items():
            if value == j:
                print(f"| #{index + 1} {key.capitalize()} with {value} sales")
        index += 1
    
# Functions that shows gross and net income
def totalSales():
    if os.path.getsize("sales.json") == 0:
        print("No sales saved yet, create one before using this option")
        return False
    else:
        with open("sales.json", 'r', encoding="utf-8") as old_json:
            salesSaved = json.load(old_json)
            
    if os.path.getsize("inventory.json") == 0:
        print("No products saved in inventory, add a product before using this option")
        return False
    else:
        with open("inventory.json", 'r', encoding="utf-8") as old_json:
            inventorySaved = json.load(old_json)
            
    discountYes = 0
    discountNo = 0
    for i in salesSaved:
        discountYes += i["totalSale"]
        for j in inventorySaved:
            if i["product"]["name"] == j["name"]:
                discountNo += i["unitsSold"] * j["price"]
                break
    
    print(f"""\n
          ************* NET AND GROSS INCOME *************
          |- Gross: ${discountNo:.2f}
          |- Net: ${discountYes:.2f}
          """)
        