# Smart Restaurant Management System - Ayyubi Mustafa
from data import order_history

def dashboard():
    print("\n=-=-=-=-=-= RESTAURANT DASHBOARD =-=-=-=-=-=")
    if not order_history:
        print("No completed orders yet.")
        return
    total_orders = len(order_history)
    total_revenue = sum(o["total"] for o in order_history)
    total_items = sum(o["quantity"] for o in order_history)
    item_counts = {}
    for o in order_history:
        for item, qty in o["items"].items():
            item_counts[item] = item_counts.get(item, 0) + qty
    most_ordered = None
    best_qty = 0
    for item, qty in item_counts.items():
        if qty > best_qty:
            best_qty = qty
            most_ordered = item
    print(f"Total Orders:        {total_orders}")
    print(f"Total Revenue:       Rs. {total_revenue:.2f}")
    print(f"Total Items Sold:    {total_items}")
    print(f"Most Ordered Item:   {most_ordered} ({best_qty})")
    print(f"Average Order Value: Rs. {total_revenue / total_orders:.2f}")
    print("============================================")

