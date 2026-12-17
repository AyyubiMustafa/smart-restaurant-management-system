# Smart Restaurant Management System - Ayyubi Mustafa
from menu import view_menu
from customer import register_customer
from order import add_items, view_order, remove_item, update_quantity
from billing import generate_bill
from dashboard import dashboard

def main():
    while True:
        print("\n========================================")
        print("     SMART RESTAURANT MANAGEMENT")
        print("========================================")
        print("1. View Restaurant Menu")
        print("2. Register Customer")
        print("3. Place New Order")
        print("4. View Current Order")
        print("5. Add More Items")
        print("6. Remove Item")
        print("7. Update Item Quantity")
        print("8. Generate Customer Bill")
        print("9. View Restaurant Dashboard")
        print("10. Exit")
        print("========================================")
        choice = input("Enter your choice: ")
        if choice == "1":
            view_menu()
        elif choice == "2":
            register_customer()
        elif choice == "3" or choice == "5":
            add_items()
        elif choice == "4":
            view_order()
        elif choice == "6":
            remove_item()
        elif choice == "7":
            update_quantity()
        elif choice == "8":
            generate_bill()
        elif choice == "9":
            dashboard()
        elif choice == "10":
            print("\nThanks For Using SRMS!")
            break
        else:
            print("Invalid Option. Please Choose Correct Option.")

main()
