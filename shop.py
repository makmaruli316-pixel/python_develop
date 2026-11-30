shop = {
    "laptop" : 1900,
    "phone" : 900,
    "tablet" : 800,
    "microphone" : 190,
}

print("Welcome to the shop!")

while True:
    print(
    """
    What do you want to do? 
    
    [0] - show shop details
    [1] - add shop details
    [2] - change item price
    [3] - delete item
    [4] - exit
    
    """
    )

    answer = int(input("Enter your choice: "))

    if answer == 0:
        print("=== SHOP DETAILS ===")

        for key, value in shop.items():
            print(f"{key}: {value}")

    elif answer == 1:
        print("=== ADD SHOP DETAILS ===")

        while True:
            name = input("Enter a name of item: ")
            price = input("Enter a price of item: ")

            if name not in shop:
                shop[name] = price
                break
            else:
                print(f"Sorry, {name} already exists.")
    elif answer == 2:
        print("=== CHANGE ITEM PRICE ===")

        while True:
            name = input("Enter a name of item: ")

            if name not in shop:
                print(f"Sorry, we don't have {name}.")
            else:
                price = input(f"Enter a new price of {name}: ")
                shop[name] = price
                break

    elif answer == 3:
        print("=== DELETE ITEM ===")

        while True:
            name = input("Enter a name of item you want to delete: ")
            if name not in shop:
                print(f"Sorry, we don't have {name}. Try again.")
            else:
                shop.pop(name)
                break

    elif answer == 4:
        print("=== EXIT ===")
        break