
# ==========================================
# SCOOP & SERVE - ICE CREAM SHOP
# ==========================================


# 1. SHOP INFORMATION

shop = {
    "name": "Scoop & Serve",
    "money": 100.00,
    "orders_completed": 0
}


# 2. FLAVOUR DATA

flavours = {
    "Vanilla": {"price": 2.00, "stock": 10},
    "Chocolate": {"price": 2.50, "stock": 10},
    "Strawberry": {"price": 2.25, "stock": 10},
    "Mint": {"price": 2.50, "stock": 8},
    "Cookies and Cream": {"price": 3.00, "stock": 8}
}


# 3. ICE CREAM SIZES

sizes = {
    "Small": 1.00,
    "Medium": 1.50,
    "Large": 2.00
}


# 4. TOPPINGS

toppings = {
    "Sprinkles": 0.50,
    "Chocolate Sauce": 0.75,
    "Strawberry Sauce": 0.75,
    "Oreo Crumbs": 0.80,
    "Cheesecake Bites": 1.00
}


# 5. CUSTOMER INFORMATION

customer = {
    "name": "",
    "orders": 0,
    "loyalty_points": 0
}

order_history = []


# 6. DISCOUNTS

discounts = {
    "No Discount": 0,
    "Student": 10,
    "Special Offer": 20
}


# 7. DELIVERY OPTIONS

delivery = {
    "Collection": 0.00,
    "Standard Delivery": 3.50,
    "Express Delivery": 5.00
}


# 8. PAYMENT METHODS

payment_methods = [
    "Cash",
    "Card",
    "Contactless"
]


# 9. SALES INFORMATION

sales = {
    "daily_revenue": 0.00,
    "total_customers": 0,
    "flavour_sales": {}
}


# 10. CUSTOMER FEEDBACK

feedback = []


# ==========================================
# SELECTION FUNCTION
# ==========================================

def choose_option(options, title):

    choices = list(options.keys()) if isinstance(options, dict) else list(options)

    while True:

        print(f"\n{title}")

        for option in choices:
            print(f"- {option}")

        choice = input("\nEnter your choice: ").strip()

        for option in choices:

            if choice.casefold() == option.casefold():
                return option

        print("Invalid choice. Please try again.")


# ==========================================
# DISPLAY ICE CREAM MENU
# ==========================================

def display_menu():

    print("\n========== ICE CREAM MENU ==========")

    for flavour, details in flavours.items():

        print(f"{flavour} - £{details['price']:.2f}")
        print(f"Stock remaining: {details['stock']}")

    print("====================================")


# ==========================================
# DISPLAY TOPPINGS
# ==========================================

def display_toppings():

    print("\n========== AVAILABLE TOPPINGS ==========")

    for topping, price in toppings.items():

        print(f"{topping} - £{price:.2f}")

    print("========================================")


# ==========================================
# DISPLAY SIZES
# ==========================================

def display_sizes():

    print("\n========== ICE CREAM SIZES ==========")

    for size, price in sizes.items():

        print(f"{size} - £{price:.2f}")

    print("=====================================")


# ==========================================
# DISCOUNT SYSTEM
# ==========================================

def apply_discount(total):

    available_discounts = discounts.copy()

    if customer["loyalty_points"] >= 50:
        available_discounts["Loyalty"] = 15

    discount_name = choose_option(
        available_discounts,
        "Available discounts"
    )

    percentage = available_discounts[discount_name]

    discount_amount = total * (percentage / 100)

    final_total = total - discount_amount

    print(f"\nDiscount applied: {discount_name}")
    print(f"You saved: £{discount_amount:.2f}")

    return round(final_total, 2)


# ==========================================
# PAYMENT SYSTEM
# ==========================================

def process_payment(total):

    method = choose_option(
        payment_methods,
        "Choose your payment method"
    )

    if method == "Cash":

        while True:

            try:

                amount_paid = float(
                    input("Enter cash received: £")
                )

                if amount_paid >= total:

                    change = amount_paid - total

                    print(f"Change: £{change:.2f}")

                    return method

                else:

                    print("Insufficient payment. Try again.")

            except ValueError:

                print("Please enter a valid amount.")

    else:

        print(f"\n{method} payment successful!")

        return method


# ==========================================
# CALCULATE ORDER TOTAL
# ==========================================

def calculate_total(flavour, size, selected_toppings, delivery_option):

    total = flavours[flavour]["price"]

    total += sizes[size]

    for topping in selected_toppings:

        total += toppings[topping]

    total += delivery[delivery_option]

    return round(total, 2)


# ==========================================
# GENERATE RECEIPT
# ==========================================

def generate_receipt(order):

    print("\n========== SCOOP & SERVE RECEIPT ==========")

    print(f"Customer: {order['customer']}")
    print(f"Flavour: {order['flavour']}")
    print(f"Size: {order['size']}")

    print(
        f"Toppings: {', '.join(order['toppings']) or 'None'}"
    )

    print(f"Delivery: {order['delivery']}")
    print(f"Payment: {order['payment']}")
    print(f"Total: £{order['total']:.2f}")

    print("============================================")


# ==========================================
# PLACE AN ORDER
# ==========================================

def place_order():

    print("\n========== NEW ORDER ==========")

    name = input("Enter customer name: ").strip()

    if not name:

        print("Please enter a customer name.")
        return

    customer["name"] = name

    display_menu()

    flavour = choose_option(
        flavours,
        "Choose your ice cream flavour"
    )

    if flavours[flavour]["stock"] <= 0:

        print("Sorry, this flavour is out of stock!")
        return

    display_sizes()

    size = choose_option(
        sizes,
        "Choose your ice cream size"
    )

    display_toppings()

    selected_toppings = []

    while True:

        topping_options = {**toppings, "Done": 0}

        topping = choose_option(
            topping_options,
            "Choose a topping or type Done"
        )

        if topping == "Done":
            break

        if topping not in selected_toppings:

            selected_toppings.append(topping)

        else:

            print("You've already selected that topping!")

    delivery_option = choose_option(
        delivery,
        "Choose your delivery option"
    )

    total = calculate_total(
        flavour,
        size,
        selected_toppings,
        delivery_option
    )

    print(f"\nYour subtotal is £{total:.2f}")

    discount_choice = input(
        "Would you like to use a discount? (Yes/No): "
    ).strip().casefold()

    if discount_choice in ("yes", "y"):

        total = apply_discount(total)

    print(f"\nYour final total is £{total:.2f}")

    payment_method = process_payment(total)

    if payment_method:

        # Update stock

        flavours[flavour]["stock"] -= 1

        # Update shop information

        shop["money"] += total
        shop["orders_completed"] += 1

        # Update customer information

        customer["orders"] += 1
        customer["loyalty_points"] += 5

        # Update sales

        sales["daily_revenue"] += total
        sales["total_customers"] += 1

        sales["flavour_sales"][flavour] = (
            sales["flavour_sales"].get(flavour, 0) + 1
        )

        # Save order information

        order = {
            "customer": name,
            "flavour": flavour,
            "size": size,
            "toppings": selected_toppings.copy(),
            "delivery": delivery_option,
            "total": total,
            "payment": payment_method
        }

        order_history.append(order)

        # Display receipt

        generate_receipt(order)

        print("\nThank you for shopping with Scoop & Serve!")
        print("You've earned 5 loyalty points!")


# ==========================================
# CHECK STOCK
# ==========================================

def stock_report():

    print("\n========== STOCK REPORT ==========")

    for flavour, details in flavours.items():

        print(f"{flavour}: {details['stock']} remaining")

    print("==================================")


# ==========================================
# SALES REPORT
# ==========================================

def sales_report():

    print("\n========== SALES REPORT ==========")

    print(f"Total revenue: £{sales['daily_revenue']:.2f}")
    print(f"Customers served: {sales['total_customers']}")
    print(f"Orders completed: {shop['orders_completed']}")

    if sales["flavour_sales"]:

        best_seller = max(
            sales["flavour_sales"],
            key=sales["flavour_sales"].get
        )

        print(f"Best-selling flavour: {best_seller}")

    else:

        print("No sales recorded yet.")

    print("==================================")


# ==========================================
# ORDER HISTORY
# ==========================================

def view_order_history():

    print("\n========== ORDER HISTORY ==========")

    if not order_history:

        print("No orders have been placed yet.")

    for order in order_history:

        print(
            f"{order['customer']} - "
            f"{order['flavour']} - "
            f"£{order['total']:.2f}"
        )

    print("===================================")


# ==========================================
# CUSTOMER FEEDBACK
# ==========================================

def collect_feedback():

    name = input("Enter your name: ").strip()

    comment = input("Leave your feedback: ").strip()

    if name and comment:

        feedback.append({
            "name": name,
            "comment": comment
        })

        print("Thank you for your feedback!")

    else:

        print("Please enter your name and feedback.")


# ==========================================
# MAIN MENU
# ==========================================

def main():

    print("\n================================")
    print("      WELCOME TO SCOOP & SERVE")
    print("================================")

    menu_options = {
        "Menu": "View Ice Cream Menu",
        "Toppings": "View Available Toppings",
        "Sizes": "View Ice Cream Sizes",
        "Order": "Place an Order",
        "Stock": "Check Stock",
        "Sales": "View Sales Report",
        "History": "View Order History",
        "Feedback": "Leave Feedback",
        "Exit": "Close the Shop"
    }

    while True:

        print("\n========== MAIN MENU ==========")

        for command, description in menu_options.items():

            print(f"{command} - {description}")

        choice = choose_option(
            menu_options,
            "What would you like to do?"
        )

        if choice == "Menu":

            display_menu()

        elif choice == "Toppings":

            display_toppings()

        elif choice == "Sizes":

            display_sizes()

        elif choice == "Order":

            place_order()

        elif choice == "Stock":

            stock_report()

        elif choice == "Sales":

            sales_report()

        elif choice == "History":

            view_order_history()

        elif choice == "Feedback":

            collect_feedback()

        elif choice == "Exit":

            print("\nThank you for visiting Scoop & Serve!")
            print("Have a lovely day!")

            break


# ==========================================
# START PROGRAMME
# ==========================================

if __name__ == "__main__":

    main()
