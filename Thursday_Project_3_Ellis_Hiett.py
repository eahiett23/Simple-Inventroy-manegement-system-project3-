"""
Inventory Management System
DS 3850 - Thursday Project 3
Ellis Hiett
"""

inventory = []

def display_menu():
    print("\n" + "="*40)
    print(" INVENTORY MANAGEMENT SYSTEM")
    print("="*40)
    print("1. View all products")
    print("2. Add new product")
    print("3. Update quantity")
    print("4. Search product")
    print("5. Remove product")
    print("6. Calculate inventory value")
    print("7. Low stock alert")
    print("8. Exit")
    print("="*40)

def view_all_products(inventory):
    """Display all products in formatted table"""
    #if inventory is empty
    if not inventory:
        print("\nNo products in inventory.")
        return
    for product in (inventory):
        print("-" * 40)
        print(f"Name: {product['name']}")
        print(f"Category: {product['category']}")
        print(f"Quantity: {product['quantity']}")
        print(f"Price: ${float(product['price']):.2f}")
        print("-"*40)
    
def add_product(inventory):
    """Add new product to inventory"""
    name = input("Enter product name: ")
    #make sure product has name
    validname = len(name)
    if validname == 0:
        name = input("Product name cannot be empty, Please enter a name: ")
        validname = len(name)
        if validname == 0:
            print("Product name cannot be empty, returning to menu.")
            return
    #duplicate product check in inventory
    for product in inventory:
        if product['name'] == name:
            print("Product already exists in inventory, returning to menu.")
            return
    catagory = input("Enter product category: ")
    #make sure product has catagory
    validcatagory = len(catagory)
    if validcatagory == 0:
        catagory = input("Product category cannot be empty, Please enter a category: ")
        validcatagory = len(catagory)
        if validcatagory == 0:
            print("Product category cannot be empty, returning to menu.")
            return
    quantity = input("Enter product quantity: ")
    #make sure quantity has a number
    quantnumb = quantity.isnumeric()
    if quantnumb == False or quantity == "":
        quantity = int(input("Quantity cannot be empty, Please enter a number: "))
        quantnumb = str(quantity).isnumeric()
        if quantnumb == False or quantity == "":
            print("Quantity cannot be empty, returning to menu.")
            return
    #make sure quantity is positive
    if int(quantity) < 0:
        quantity = int(input("Quantity cannot be negative, Please enter a positive number: "))
        if quantity < 0:
            print("Quantity cannot be negative, returning to menu.")
            return
    price = input("Enter product price: ")
    #make sure price is a number and positive
    pricevalidatenumber = price.isdigit()
    if pricevalidatenumber == False or price == "":
        price = float(input("Price cannot be empty, Please enter a number: "))
        pricevalidatenumber = price.is_integer()
        if pricevalidatenumber == False or price == "":
            print("Price cannot be empty, returning to menu.")
            return
    priceformated = float(price)
    if priceformated < 0:
        price = float(input("Price cannot be negative, Please enter a positive number: "))
        pricevalidatenumber = price.is_integer()
    if pricevalidatenumber == False or price == "":
        price = float(input("Price cannot be empty, Please enter a number: "))
        pricevalidatenumber = price.is_integer()
        if pricevalidatenumber == False or price == "":
            print("Price cannot be empty, returning to menu.")
            return
        if price < 0:
            print("Price cannot be negative, returning to menu.")
            return
    
    product = {"name": name, "category": catagory, "quantity": quantity, "price": price}
    inventory.append(product)
    print(f"Product '{name}' added successfully!")
    print(inventory)

def update_quantity(inventory):
    """Update quantity for existing product"""
    updatename = input("Enter product name to update quantity: ")
    if updatename == "":
        updatename = input("Product name cannot be empty, Please enter a name: ")
        if updatename == "" or updatename.isdigit():
            print("Product name cannot be empty, returning to menu.")
            return
    for product in inventory:
        if product['name'] == updatename:
            newquantity = str(input("Enter new quantity: "))
            #make sure quantity is a number
            quantnumb = newquantity.isdigit()
        else:
            print("Product not found in inventory, returning to menu.")
            return
    if quantnumb == False or newquantity == "":
        newquantity = int(input("Quantity cannot be empty, Please enter a number: "))
        quantnumb = newquantity.is_integer()
        if quantnumb == False or newquantity == "":
            print("Quantity cannot be empty, returning to menu.")
            return
    #make sure quantity is positive
    if int(newquantity) < 0:
        newquantity = int(input("Quantity cannot be negative, Please enter a positive number: "))
        if newquantity < 0:
            print("Quantity cannot be negative, returning to menu.")
            return

def search_product(inventory):
    """Search and display product by name"""
    search = input("Enter product name to search: ")
    #validate search input
    if search == "" or search.isdigit():
        search = input("Product name cannot be empty or a number, Please enter a name: ")
        if search == "" or search.isdigit():
            print("Product name cannot be empty or a number, returning to menu.")
            return
    for product in inventory:
        if product['name'] == search:
            print("-" * 40)
            print(f"Name: {product['name']}")
            print(f"Category: {product['category']}")
            print(f"Quantity: {product['quantity']}")
            print(f"Price: ${float(product['price']):.2f}")
            print("-"*40)
            return
def remove_product(inventory):
    """Remove product from inventory"""
    remove = input("Enter product name to remove: ")
    #validate remove input
    if remove == "":
        remove = input("Product name cannot be empty, Please enter a name: ")
        if remove == "":
            print("Product name cannot be empty, returning to menu.")
            return
    for product in inventory:
        if product['name'] == remove:
            inventory.remove(product)
            print(f"Product '{remove}' removed successfully!")
            return
        if product['name'] != remove:
            print("Product not found in inventory, returning to menu.")
            return
   
def calculate_inventory_value(inventory):
    """Return total value of all inventory"""
    total_value = 0
    for product in inventory:
        total_value += int(product['quantity']) * float(product['price'])
    print(f"\nTotal inventory value: ${total_value:.2f}")

def low_stock_alert(inventory, threshold=5):
    """Display products below threshold quantity"""
    threshold = 5
    for product in inventory:
        if int(product['quantity']) < threshold:
            print(f"\nLow stock alert for '{product['name']}': Only {product['quantity']} left in stock!")
    
while True:
    display_menu()
    choice = input("\nChoice: ")
    #view peoducts
    if choice == "1":
        view_all_products(inventory)

    #add new product
    if choice == "2":
        add_product(inventory)

    #update quantity
    if choice == "3":
        update_quantity(inventory)
    
    #search product
    if choice == "4":
        search_product(inventory)

    #remove product
    if choice == "5":
        remove_product(inventory)

    #calculate inventory value
    if choice == "6":
        calculate_inventory_value(inventory)
    
    #low stock alert    
    if choice == "7":
        low_stock_alert(inventory)    

    if choice == "8":
        print("\nThank you for using Inventory Manager!")
        break

    


