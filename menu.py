# Smart Restaurant Management System - Ayyubi Mustafa
food_menu = {"Burger": 450, "Pizza": 1200, "Zinger": 550, "Fries": 250,
             "Sandwich": 350, "Cold Drink": 100, "Tea": 80}

def view_menu():
    print("\n=-=-=-=-=-= RESTAURANT FOOD MENU =-=-=-=-=-=")
    for item, price in food_menu.items():
        print(f"{item:<20} Rs. {price}")
    print("==========================================")

