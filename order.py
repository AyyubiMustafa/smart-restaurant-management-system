# Smart Restaurant Management System - Ayyubi Mustafa
from menu import food_menu, view_menu
from data import customers, orders
from customer import need_customer
import data

def add_items():
    if need_customer():
        return
    view_menu()
    while True:
        item = input("Enter item name (or 'done' to finish): ").title()
        if item == "Done":
            break
        if item not in food_menu:
            print("Item not present in menu. Please select from menu.")
            continue
        qty_text = input(f"Enter quantity for {item}: ")
        if not qty_text.isdigit() or int(qty_text) <= 0:
            print("Invalid quantity.")
            continue
        qty = int(qty_text)
        order = orders[data.current_table]
        order[item] = order.get(item, 0) + qty
        print(f"{qty} x {item} added. Total {item} in order: {order[item]}")

def view_order():
    if need_customer():
        return
    order = orders[data.current_table]
    if not order:
        print("\nCurrent order is empty.")
        return
    print(f"\n--- Order for {customers[data.current_table]['name']} (Table {data.current_table}) ---")
    for item, qty in order.items():
        print(f"{item:<20} x {qty:<5} Rs. {food_menu[item] * qty}")

def remove_item():
    if need_customer():
        return
    view_order()
    item = input("Enter item name to remove: ").title()
    if item in orders[data.current_table]:
        del orders[data.current_table][item]
        print(f"{item} removed from order.")
    else:
        print("Item not found in current order.")

def update_quantity():
    if need_customer():
        return
    view_order()
    item = input("Enter item name to update: ").title()
    if item not in orders[data.current_table]:
        print("Item not found in current order.")
        return
    qty_text = input("Enter new quantity (0 to remove): ")
    if not qty_text.isdigit():
        print("Invalid quantity.")
        return
    qty = int(qty_text)
    if qty == 0:
        del orders[data.current_table][item]
        print(f"{item} removed.")
    else:
        orders[data.current_table][item] = qty
        print(f"{item} quantity updated to {qty}.")

