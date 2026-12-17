# Smart Restaurant Management System - Ayyubi Mustafa
from menu import food_menu
from data import customers, orders, order_history
from customer import need_customer
import data

def generate_bill():
    if need_customer():
        return
    order = orders[data.current_table]
    if not order:
        print("\nOrder is empty. Cannot generate bill.")
        return
    customer = customers[data.current_table]
    print("\n==========================================")
    print("              CUSTOMER BILL")
    print("==========================================")
    print(f"Customer: {customer['name']}    Table: {customer['table']}")
    print("------------------------------------------")
    subtotal = 0
    total_qty = 0
    for item, qty in order.items():
        line_total = food_menu[item] * qty
        subtotal += line_total
        total_qty += qty
        print(f"{item:<15} x {qty:<4} @ Rs.{food_menu[item]:<6} = Rs. {line_total}")
    tax = subtotal * 5 / 100
    grand_total = subtotal + tax
    print("------------------------------------------")
    print(f"Subtotal:        Rs. {subtotal:.2f}")
    print(f"Service Tax 5%:  Rs. {tax:.2f}")
    print(f"Grand Total:     Rs. {grand_total:.2f}")
    print("==========================================")
    order_history.append({"customer": customer["name"], "table": data.current_table,
                          "items": dict(order), "quantity": total_qty,
                          "total": grand_total})
    orders[data.current_table] = {}
    print("Bill generated. Thank you!")

