# Clothing Store System with User Authentication and Cart Functionality

dress = ["White shirt", "T-shirt", "Jeans", "Shorts", "Sweater", "Jacket"]
stock = [100, 50, 75, 30, 200, 55]
price = [10.99, 15.55, 20.00, 30.00, 25.00, 50.00]

def welcome_banner():
    print("=" * 50)
    print("         WELCOME TO THE CLOTHING STORE")
    print("=" * 50)

def create_account():
    username = input("Enter a new username: ")
    try:
        with open("username.txt", "r") as file:
            if username in file.read():
                print("Username already exists. Please choose another.")
                return False
    except FileNotFoundError:
        pass  # No file yet

    password = input("Enter your password: ")
    with open("username.txt", "a") as file:
        file.write(username + "," + password + "\n")
    print("✅ Account created successfully!")
    return True

def login():
    username = input("Enter your username: ")
    password = input("Enter your password: ")
    try:
        with open("username.txt", "r") as file:
            for line in file:
                if f"{username},{password}" in line.strip():
                    print("✅ Login successful!")
                    return True
    except FileNotFoundError:
        pass
    print("❌ Invalid username or password.")
    return False

def show_items():
    print("\n🛍️ Available Items:")
    for i in range(len(dress)):
        print(f"{i + 1}. {dress[i]} - Stock: {stock[i]} - Price: ${price[i]:.2f}")

def add_to_cart(cart):
    show_items()
    item_number = input("Enter the item number to add to cart: ")
    if item_number.isdigit() and 1 <= int(item_number) <= len(dress):
        item_index = int(item_number) - 1
        if stock[item_index] == 0:
            print("⚠️ Sorry, this item is out of stock.")
            return
        quantity = input(f"How many {dress[item_index]} to add to cart? ")
        if quantity.isdigit() and 1 <= int(quantity) <= stock[item_index]:
            quantity = int(quantity)
            cart.append((dress[item_index], quantity, price[item_index]))
            stock[item_index] -= quantity
            print(f"✅ {quantity} {dress[item_index]} added to cart.")
        else:
            print("❌ Invalid quantity.")
    else:
        print("❌ Invalid item number.")

def remove_from_cart(cart):
    if not cart:
        print("🛒 Your cart is empty.")
        return
    print("\n🗑️ Items in your cart:")
    for i, item in enumerate(cart):
        print(f"{i + 1}. {item[0]} (x{item[1]}) - ${item[1] * item[2]:.2f}")
    item_number = input("Enter the item number to remove: ")
    if item_number.isdigit() and 1 <= int(item_number) <= len(cart):
        item_index = int(item_number) - 1
        removed = cart.pop(item_index)
        stock[dress.index(removed[0])] += removed[1]
        print(f"🗑️ Removed {removed[1]} {removed[0]} from cart.")
    else:
        print("❌ Invalid selection.")

def buy_item():
    show_items()
    item_number = input("Enter the item number to buy directly: ")
    if item_number.isdigit() and 1 <= int(item_number) <= len(dress):
        item_index = int(item_number) - 1
        if stock[item_index] == 0:
            print("⚠️ Item out of stock.")
            return
        quantity = input(f"How many {dress[item_index]} do you want to buy? ")
        if quantity.isdigit() and 1 <= int(quantity) <= stock[item_index]:
            quantity = int(quantity)
            total = quantity * price[item_index]
            stock[item_index] -= quantity
            print(f"🛍️ You bought {quantity} {dress[item_index]} for ${total:.2f}")
        else:
            print("❌ Invalid quantity.")
    else:
        print("❌ Invalid item number.")

def checkout(cart):
    if not cart:
        print("🛒 Your cart is empty.")
        return
    print("\n🧾 Final Cart Summary:")
    total_bill = 0
    for i, item in enumerate(cart):
        item_total = item[1] * item[2]
        total_bill += item_total
        print(f"{i + 1}. {item[0]} (x{item[1]}) - ${item_total:.2f}")
    print(f"\n💰 Total Bill: ${total_bill:.2f}")
    print("🎉 Thank you for shopping with us!")

def user_menu():
    cart = []
    while True:
        print("\n" + "-" * 40)
        print("User Menu:")
        print("1. Show Items")
        print("2. Add to Cart")
        print("3. Remove from Cart")
        print("4. Buy Item Directly")
        print("5. Checkout")
        print("6. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            show_items()
        elif choice == "2":
            add_to_cart(cart)
        elif choice == "3":
            remove_from_cart(cart)
        elif choice == "4":
            buy_item()
        elif choice == "5":
            checkout(cart)
        elif choice == "6":
            print("👋 Exiting... Thank you!")
            break
        else:
            print("❌ Invalid option. Please choose between 1-6.")

def main():
    welcome_banner()
    while True:
        print("\nMain Menu:")
        print("1. Create Account")
        print("2. Login")
        print("3. Exit")
        main_choice = input("Enter your choice: ")

        if main_choice == "1":
            create_account()
        elif main_choice == "2":
            if login():
                user_menu()
        elif main_choice == "3":
            print("👋 Goodbye!")
            break
        else:
            print("❌ Invalid option. Try again.")

if __name__ == "__main__":
    main()
