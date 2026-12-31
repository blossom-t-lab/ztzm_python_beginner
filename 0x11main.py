menu = [
    "1. Add item to cart",
    "2. Remove item from cart",
    "3. View cart",
    "4. Checkout",
]
cart = {}  # item name -> quantity

print("Welcome to MiniMart!")

while True:
    print()
    for option in menu:
        print(option)

    choice = input("Choose an option: ").strip()

    if choice == "1":
        item = input("Enter item name: ").strip().title()
        quantity = input("Enter quantity: ").strip()

        if item == "":
            print("Item name cannot be empty.")
        elif not quantity.isdecimal() or int(quantity) == 0:
            print("Quantity must be a whole number above 0.")
        else:
            cart[item] = cart.get(item, 0) + int(quantity)
            print(f"{item} added to cart.")

    elif choice == "2":
        item = input("Enter item name to remove: ").strip().title()

        if item in cart:
            del cart[item]
            print(f"{item} removed from cart.")
        else:
            print(f"{item} not found in cart.")

    elif choice == "3":
        if cart:
            print("Your cart contains:")
            print(cart)
        else:
            print("Your cart is empty.")

    elif choice == "4":
        print("Thank you for shopping! You bought:")
        if cart:
            print(cart)
        else:
            print("Nothing (your cart was empty).")
        break

    else:
        print("Invalid option. Please choose 1-4.")

    print("-----")
