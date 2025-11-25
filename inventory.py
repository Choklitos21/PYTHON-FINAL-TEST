# Import liberies to use os (opertive system) and json to save all the info and not lose it
import os
import json

# Functions to add a new product to the json file, if the product already exists, it will show a message
def createProduct():
    properties = setProperties(True)
    
    product = {
        "name": properties[0],
        "autor": properties[1],
        "category": properties[2],
        "price": properties[3],
        "stock": properties[4]
    }
    
    if os.path.getsize("inventory.json") == 0:
        inventorySaved = []
    else:
        with open("inventory.json", 'r', encoding="utf-8") as old_json:
            inventorySaved = json.load(old_json)
            
    for i in inventorySaved:
        if i["name"] == product["name"] and i["category"] == product["category"]:
            print("\n************* PRODUCT ALREADY IN INVENTORY *************")
            return
    
    inventorySaved.append(product)
            
    with open("inventory.json", "w", encoding="utf-8") as new_json:
        json.dump(inventorySaved, new_json, indent=4)
        
    print(f"""
          ************ PRODUCT SAVED ************
          Name: {properties[0].capitalize()}
          Autor: {properties[1].capitalize()}
          Category: {properties[2].capitalize()}
          Price: ${properties[3]:.2f}
          Stock: {properties[4]}
        """)
    
    return inventorySaved
        
# Functions to find an specific product that is already saved, if it doesnt exist, it will show a error message
def searchProduct(product):
    productName = product
    if not productName:
        while True:
            try:
                productName = str(input("Whats the product name to search?: ")).lower()
                if not productName.isalnum():
                    print("Product name can only be letters, try again")
                    continue
                break
            except ValueError:
                print("Entry not valid, please use only leters")
            
    if os.path.getsize("inventory.json") == 0:
        print("No products saved in inventory, add a product before using this option")
        return False
    else:
        with open("inventory.json", 'r', encoding="utf-8") as old_json:
            inventorySaved = json.load(old_json)
    
    itemFound = {}
    for i in inventorySaved:
        if i["name"] == productName:
            itemFound = i
    
    if itemFound:
        print(f"""
            \n************* PRODUCT *************
            Name: {itemFound["name"].capitalize()}
            Autor: {itemFound["autor"].capitalize()}
            Category: {itemFound["category"].capitalize()}
            Price: ${itemFound["price"]:.2f}
            Stock: {itemFound["stock"]}
            """)
    else:
        print("\n************* ITEM NOT FOUND *************")
        return False
    
    return itemFound

# Functions to show all producs saved until know, if theres none saved yet, it will show a message for that
def listAllProducts():
    
    if os.path.getsize("inventory.json") == 0:
        print("No products saved in inventory, add a product before using this option")
        return False
    else:
        with open("inventory.json", 'r', encoding="utf-8") as old_json:
            inventorySaved = json.load(old_json)
            
    count = 1
    for i in inventorySaved:
        print(f"""
            ************* PRODUCT #{count} *************
            Name: {i["name"].capitalize()}
            Autor: {i["autor"].capitalize()}
            Category: {i["category"].capitalize()}
            Price: ${i["price"]:.2f}
            Stock: {i["stock"]}
            """)
        count += 1

# Function to update a product that already exists
def updateProduct():
    while True:
        try:
            productName = str(input("Whats the product name to update?: ")).lower()
            if not productName.isalnum():
                print("Product name can only be letters, try again")
                continue
            break
        except ValueError:
            print("Entry not valid, please use only leters")
            
    if os.path.getsize("inventory.json") == 0:
        print("No products saved in inventory, add a product before using this option")
        return False
    else:
        with open("inventory.json", 'r', encoding="utf-8") as old_json:
            inventorySaved = json.load(old_json)
        
    properties = setProperties(False)
    
    for i in inventorySaved:
        if i["name"] == productName:
            i["autor"] = properties[1]
            i["category"] = properties[2]
            i["price"] = properties[3]
            i["stock"] = properties[4]
            
            with open("inventory.json", "w", encoding="utf-8") as new_json:
                json.dump(inventorySaved, new_json, indent=4)
                
                print(f"""
            ************* PRODUCT UPDATED *************
            Name: {i["name"].capitalize()}
            Autor: {i["autor"].capitalize()}
            Category: {i["category"].capitalize()}
            Price: ${i["price"]:.2f}
            Stock: {i["stock"]}
            """)
            
            return
    
    print("""************* PRODUCT NOT FOUND *************""")
    return None

# Functions to delete a product that already exists
def deleteProduct():
    while True:
        try:
            productName = str(input("Whats the product name to delete?: ")).lower()
            if not productName.isalnum():
                print("Product name can only be letters, try again")
                continue
            break
        except ValueError:
            print("Entry not valid, please use only leters")
            
    if os.path.getsize("inventory.json") == 0:
        print("No products saved in inventory, add a product before using this option")
        return False
    else:
        with open("inventory.json", 'r', encoding="utf-8") as old_json:
            inventorySaved = json.load(old_json)
            
    for i in inventorySaved:
        if i["name"] == productName:
            print(f"""
            ************* PRODUCT DELETED *************
            Name: {i["name"].capitalize()}
            Autor: {i["autor"].capitalize()}
            Category: {i["category"].capitalize()}
            Price: ${i["price"]:.2f}
            Stock: {i["stock"]}
            """)
            inventorySaved.pop(inventorySaved.index(i))
            return True
    
    print("""************* PRODUCT NOT FOUND *************""")
    return None

# Function that as to the user the properties of the product, if the function gets False on the variable "Flag" it wont ask for the product name
def setProperties(flag):
    if flag:
        while True:
            try:
                productName = str(input("Whats the product name?: ")).lower()
                if not productName.isalnum():
                    print("Product name incorrect, try again")
                    continue
                break
            except (ValueError, KeyboardInterrupt):
                print("Entry not valid, please use only leters")
    else:
        productName = ""
            
    while True:
        try:
            productAutor = str(input("Whats the product Autor?: ")).lower()
            if not productAutor.isalpha():
                print("Autor name can only be letters, try again")
                continue
            break
        except (ValueError, KeyboardInterrupt):
            print("Entry not valid, please use only leters")
    
    while True:
        try:
            productCategory = str(input("Whats the product Category?: ")).lower()
            if not productCategory.isalpha():
                print("Category can only be letters, try again")
                continue
            break
        except (ValueError, KeyboardInterrupt):
            print("Entry not valid, please use only leters")
    
    while True:
        try:
            productPrice = float(input("Whats the product Price?: "))
            if not productPrice:
                print("Price can only be numbers, try again")
                continue
            elif productPrice <= 0:
                print("Price has to be more than 0, try again")
                continue
            break
        except (ValueError, KeyboardInterrupt):
            print("Entry not valid, please use only numbers higher than 0")
            
    while True:
        try:
            productStock = int(input("Whats the product stock?: "))
            if not productStock:
                print("Product stock can only be numbers and cannot be a fraction, try again")
                continue
            elif productPrice < 0:
                print("Stock has to be 0 or more, try again")
                continue
            break
        except (ValueError, KeyboardInterrupt):
            print("Entry not valid, please use only numbers")
            
    
    return productName, productAutor, productCategory, productPrice, productStock