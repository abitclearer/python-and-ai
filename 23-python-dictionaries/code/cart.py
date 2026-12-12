cart = {}
print("Welcome to the shopping cart!")

while True:
    print("1 Add | 2 Change | 3 Remove | 4 Show | 5 Quit")
    choice = input("Choose 1-5: ")
    match choice:
        case "1":
            name = input("Item name: ")
            price = float(input("Price: "))
            quantity = int(input("Quantity: "))
            if name in cart:
                print("That item is already in the cart.")
            else:
                cart[name] = {"price": price, "quantity": quantity}
                print("Item added.")
        case "2":
            name = input("Item to change: ")
            if name not in cart:
                print("That item isn't in the cart.")
                continue
            price = float(input("New price: "))
            quantity = int(input("New quantity: "))
            cart[name] = {"price": price, "quantity": quantity}
            print("Item changed.")
        case "3":
            name = input("Item to remove: ")
            if name not in cart:
                print("That item isn't in the cart.")
            else:
                del cart[name]
                print("Item removed.")
        case "4":
            for name in cart.keys():
                info = cart[name]
                print(f"{name}: ${info['price']} x {info['quantity']}")
        case "5":
            print("Bye!")
            break
        case _:
            print("Sorry, that's not an option.")

# Output (input: 1 | headphones | 59.99 | 1 | 1 | coffee beans | 12.99 | 2 | 2 | mouse | 2 | coffee beans | 13.49 | 3 | 4 | 3 | water | 3 | headphones | 4 | 5):
# Welcome to the shopping cart!
# 1 Add | 2 Change | 3 Remove | 4 Show | 5 Quit
# Choose 1-5: 1
# Item name: headphones
# Price: 59.99
# Quantity: 1
# Item added.
# 1 Add | 2 Change | 3 Remove | 4 Show | 5 Quit
# Choose 1-5: 1
# Item name: coffee beans
# Price: 12.99
# Quantity: 2
# Item added.
# 1 Add | 2 Change | 3 Remove | 4 Show | 5 Quit
# Choose 1-5: 2
# Item to change: mouse
# That item isn't in the cart.
# 1 Add | 2 Change | 3 Remove | 4 Show | 5 Quit
# Choose 1-5: 2
# Item to change: coffee beans
# New price: 13.49
# New quantity: 3
# Item changed.
# 1 Add | 2 Change | 3 Remove | 4 Show | 5 Quit
# Choose 1-5: 4
# headphones: $59.99 x 1
# coffee beans: $13.49 x 3
# 1 Add | 2 Change | 3 Remove | 4 Show | 5 Quit
# Choose 1-5: 3
# Item to remove: water
# That item isn't in the cart.
# 1 Add | 2 Change | 3 Remove | 4 Show | 5 Quit
# Choose 1-5: 3
# Item to remove: headphones
# Item removed.
# 1 Add | 2 Change | 3 Remove | 4 Show | 5 Quit
# Choose 1-5: 4
# coffee beans: $13.49 x 3
# 1 Add | 2 Change | 3 Remove | 4 Show | 5 Quit
# Choose 1-5: 5
# Bye!
