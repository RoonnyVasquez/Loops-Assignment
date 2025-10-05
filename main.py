MENU = {
    1: {"name": "Taco", "price": 2.50},
    2: {"name": "Burrito", "price": 4.00},
    3: {"name": "Nachos", "price": 5.50},
    4: {"name": "Soft Drink", "price": 1.50}
}

order_items = []
total_price = 0.0


def display_menu():
    """Prints the Taco Palace menu."""
    print("\nTaco Palace Menu")
    for item_number, details in MENU.items():
        print(f"{item_number}. {details['name']}")
    print("5. Quit")


def get_item_price(item_number):
    """Retrieves the price of a selected item."""
    return MENU.get(item_number, {}).get("price", 0.0)


def get_item_name(item_number):
    """Retrieves the name of a selected item."""
    return MENU.get(item_number, {}).get("name", "Unknown Item")


def main():
    """Main function to run the ordering system."""
    global total_price
    global order_items
    print("Welcome to Taco Palace! Please view the menu below and make a selection.")

    while True:
        display_menu()
        try:
            selection = int(input("User entered: "))

            if selection == 5:
                break
            elif selection in MENU:
                item_name = get_item_name(selection)
                item_price = get_item_price(selection)

                print(f"You selected a {item_name}")

                order_items.append(item_name)
                total_price += item_price
            else:
                print("Invalid selection. Please choose a number from 1 to 5.")
        except ValueError:
            print("Invalid input. Please enter a number.")


    if order_items:
        ordered_string = ", ".join(order_items)
        print(f"You ordered a {ordered_string}. Your total is ${total_price:.2f}.")
    else:
        print("You didn't order anything. Goodbye!")


if __name__ == "__main__":
    main()

