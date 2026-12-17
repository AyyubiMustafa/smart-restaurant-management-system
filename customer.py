# Smart Restaurant Management System - Ayyubi Mustafa
from data import customers, orders
import data

def register_customer():
    
    name = input("Enter Customer Name: ")
    contact = input("Enter Contact Number: ")
    table = input("Enter Table Number: ")
    customers[table] = {"name": name, "contact": contact, "table": table}
    if table not in orders:
        orders[table] = {}
    data.current_table = table
    print(f"\nCustomer {name} registered at Table {table} successfully!")

def need_customer():
    if data.current_table is None:
        print("\nPlease register a customer first (Option 2).")
        return True
    return False

