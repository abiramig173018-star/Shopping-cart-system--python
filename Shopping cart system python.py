# Shopping Cart Program with Product Menu

# Available products
products = {
    1: {"name": "T-shirt", "price": 400},
    2: {"name": "Jeans", "price": 1199},
    3: {"name": "Shoes", "price": 1999},
    4: {"name": "Watch", "price": 999},
    5: {"name": "Sunglasses", "price": 799},
    6: {"name": "Perfume", "price":1000},
    7: {"name": "Sandals", "price":699},
    8: {"name": "Trousers", "price":800},
    9: {"name": "Bucket hat", "price":299},
    10: {"name": "Jacket", "price":899}
}

cart = {}

def show_products():
    print("\n===== AVAILABLE PRODUCTS =====")
    for pid, info in products.items():
        print(f"{pid}. {info['name']} - ₹{info['price']}")

def add_to_cart():
    show_products()
    try:
        choice = int(input("\nEnter product number to add to cart: "))
        if choice in products:
                quantity = int(input("Enter quantity: "))
                item_name = products[choice]["name"]
                item_price = products[choice]["price"] * quantity
                if item_name in cart:
                     cart[item_name]["quantity"] += quantity
                     cart[item_name]["total"] += item_price
                else:
                     cart[item_name] = {"quantity": quantity, "total": item_price}
                     print(f"{quantity} x {item_name} added to cart!")
        else:
            print("Invalid product number.")
    except ValueError:
          print("Please enter a valid number.")

def view_cart():
    if not cart:
        print("\nYour cart is empty.")
    else:
        print("\n===== YOUR CART =====")
        for item, details in cart.items():
            print(f"{item} - {details['quantity']} pcs - ₹{details['total']}")
        total_bill()
def remove_from_cart():
    if not cart:
        print("\nYour cart is empty.")
        return
    print("\n===== REMOVE ITEM =====")
    for i, item in enumerate(cart.keys(), 1):
        print(f"{i}. {item}")
    try:
        choice = int(input("Enter item number to remove: "))
        if 1 <= choice <= len(cart):
            item_to_remove = list(cart.keys())[choice - 1]
            del cart[item_to_remove]
            print(f"{item_to_remove} removed from cart.")
        else:
            print("Invalid choice.")
    except ValueError:
        print("Please enter a valid number.")
        
def total_bill():
    total = sum(item["total"] for item in cart.values())
    print(f"\nTotal amount: ₹{total}")

def main():
    while True:
        print("\n===== SHOPPING MENU =====")
        print("1. Show Products")
        print("2. Add to Cart")
        print("3. View Cart")
        print("4. Remove Item")
        print("5. Checkout & Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            show_products()
        elif choice == '2':
            add_to_cart()
        elif choice == '3':
            view_cart()
        elif choice == '4':
            remove_from_cart()
        elif choice == '5':
            print("\n===== BILL SUMMARY =====")
            view_cart()
            print("Thank you for shopping with us! 🛒")
            break
        else:
            print("Invalid choice. Please select between 1-5.")


# Run the program
main()







