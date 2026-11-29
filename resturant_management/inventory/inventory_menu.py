from resturant_management.inventory.add_stock import Add_stock
from resturant_management.inventory.update_stock import Update_stock
from resturant_management.inventory.delete_stock import Delete_stock
from resturant_management.inventory.search_stock import Search_stock
from resturant_management.inventory.show_stock import Show_stock


class Inventory_menu:

    def inventory_menu(self, email, role):

        print("Email:", email)
        print("Role:", role)

        while True:

            print("\n========== INVENTORY MANAGEMENT ==========")

            if role == "admin":

                print("1 : Add Stock")
                print("2 : Search Stock")
                print("3 : Update Stock")
                print("4 : Delete Stock")
                print("5 : Show All Stock")
                print("6 : Logout")

            elif role == "staff member":

                print("1 : Search Stock")
                print("2 : Show All Stock")
                print("3 : Logout")

            else:
                print("Invalid role!")
                break

            ch = input("Enter choice : ")

            if not ch.isdigit():
                print("Invalid choice! Please enter number")
                continue

            choice = int(ch)

            if role == "admin":

                if choice == 1:

                    ob = Add_stock()
                    ob.add_stock(email)

                elif choice == 2:

                    ob = Search_stock()
                    ob.search_stock()

                elif choice == 3:

                    ob = Update_stock()
                    ob.update_stock()

                elif choice == 4:

                    ob = Delete_stock()
                    ob.delete_stock()

                elif choice == 5:

                    ob = Show_stock()
                    ob.show_stock()

                elif choice == 6:

                    print("Inventory Management Logout")
                    break

                else:
                    print("Invalid choice")

            elif role == "staff member":

                if choice == 1:

                    ob = Search_stock()
                    ob.search_stock()

                elif choice == 2:

                    ob = Show_stock()
                    ob.show_stock()

                elif choice == 3:

                    print("Staff Logout")
                    break

                else:

                    print("Access denied! You have no permission, only admin has permission")


# if __name__ == "__main__":

#     ob = Inventory_menu()
#     ob.inventory_menu("afreen@gmail.com", "admin")