# Imports from other files to use their functions
from inventory import (
    createProduct,
    deleteProduct,
    listAllProducts,
    searchProduct,
    updateProduct
)
from services import (
    newSale,
    showSales,
    allSalesByAutor,
    top3ProductsSold,
    totalSales
)

# First menu to ask the user if they want to use the Sales Menu or the Products Menu
def firstMenu():
    while True:
        print("""
            *********** MENU ***********
            1. Sales menu (Create a sale, show all sales and show reports)
            2. Products menu (CRUD)
            3. Exit
            """)
        
        optionF1Menu = str(input("Select and option from 1 to 3: "))
        match optionF1Menu:
            case "1":
                salesMenu()
            case "2":
                productsCRUDMenu()
            case "3":
                print("*********** PROGRAM FINISHED ***********")
                break
            case _:
                print("Option not valid, please use only numbers from 1 to 3: ")
        
        
# Sales Menu where an user can Create a sale, show total of sales by autor, get top 3 most sold products and show the net and goss income
def salesMenu():
    while True:
        print("""
            *********** SALES MENU ***********
            1. Create a sale
            2. Show total sales by autor
            3. Top 3 most sold products
            4. Show net and gross income
            5. Show all sales
            6. Go back
            """)
        
        optionF2Menu = str(input("Select and option from 1 to 6: "))
        match optionF2Menu:
            case "1":
                newSale()
            case "2":
                allSalesByAutor()
            case "3":
                top3ProductsSold()
            case "4":
                totalSales()
            case "5":
                showSales()
            case "6":
                print("*********** RETURNING TO FIRST MENU ***********")
                break
            case _:
                print("")       
        
# Products menu where an user can use CRUD
def productsCRUDMenu():
    while True:
        print("""
            *********** PRODUCTS MENU ***********
            1. Add product
            2. List all products
            3. Search product
            4. Update produc
            5. Delete product
            6. Go back
            """)
        
        optionF3Menu = str(input("Select and option from 1 to 6: "))
        match optionF3Menu:
            case "1":
                createProduct()
            case "2":
                listAllProducts()
            case "3":
                searchProduct("")
            case "4":
                updateProduct()
            case "5":
                deleteProduct()
            case "6":
                print("*********** RETURNING TO FIRST MENU ***********")
                break
            case _:
                print("Option not valid, please use only numbers from 1 to 5")

#To start the program with the first menu
firstMenu()