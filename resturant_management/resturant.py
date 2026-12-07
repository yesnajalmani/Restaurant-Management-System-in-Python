from resturant_management.authentication.admin.admin import Admin
from resturant_management.authentication.stafff.staff import Staff
from resturant_management.authentication.login.login import Login
from resturant_management.menu_card.food_menu import Food_menu
from resturant_management.table_booking.booking import Table_menu
from resturant_management.order.order_menu import Order_menu
from resturant_management.bill.billing import Bill_menu
from resturant_management.authentication.stafff.staff_menu import Staff_Menu
from resturant_management.inventory.inventory_menu import Inventory_menu



class Menu_management:

    def main_menu(self):
        try:

            while True:

                print("\n================================")
                print("   RESTAURANT MANAGEMENT SYSTEM")
                print("================================")
                print("1. Admin Sign In")
                print("2. Staff Sign In")
                print("3. Staff Registration")
                print("4. Exit")


                choice = input("Enter your choice: ")

                if not choice.isdigit():
                    print("Invalid choice! Please enter a number.")
                    continue

                choice = int(choice)


                if choice == 1:

                    obj = Login()
                    user = obj.admin_login()

                    if user:

                        email = user["email"]
                        role = user["role"]

                        print("\nWelcome Admin")

                        self.dashboard(email, role)

    
                elif choice == 2:

                    obj = Login()
                    user = obj.staff_login()

                    if user:

                        email = user["email"]
                        role = user["role"]

                        print("\nWelcome Staff Member")

                        self.dashboard(email, role)

                elif choice == 3:

                    print("\n========== STAFF REGISTRATION ==========")

                    obj = Staff()
                    obj.staff()

                elif choice == 4:

                    print("Thank you for using Restaurant Management System!")
                    break

                else:
                    print("Invalid choice! Please try again.")
        except Exception as e:
            print("error : e")
        
    def dashboard(self, email, role):
        try:

            while True:

                print("\n================================")
                print("       RESTAURANT DASHBOARD")
                print("================================")

                print("Email:", email)
                print("Role:", role)

                print("\n1. Staff Management")
                print("2. Food Management")
                print("3. Table Management")
                print("4. Order Management")
                print("5. Bill Management")
                print("6. Inventory Management")
                print("7. Logout")

                choice = input("\nEnter your choice: ")

                if not choice.isdigit():
                    print("Invalid choice! Please enter a number.")
                    continue

                choice = int(choice)

                if choice == 1:

                    if role == "admin":
                        obj = Staff_Menu()
                        obj.staff_menu(email, role)
                    else:
                        print("Access denied! Only admin can manage staff.")

                elif choice == 2:

                    obj = Food_menu()
                    obj.food_menu(email, role)
                elif choice == 3:

                    obj = Table_menu()
                    obj.table_menu(email, role)

                elif choice == 4:

                    obj = Order_menu()
                    obj.order_menu(email, role)

                elif choice == 5:

                    obj = Bill_menu()
                    obj.bill_menu(email, role)


                elif choice == 6:
                    obj = Inventory_menu()
                    obj.inventory_menu(email,role)

                elif choice == 7:

                    print(role, "logout successfully!")
                    break

                else:
                    print("Invalid choice! Please try again.")
        except Exception as e:
            print("error : e")
        

# if __name__ == "__main__":

#     # obj = Menu_management()
#     # obj.main_menu()
