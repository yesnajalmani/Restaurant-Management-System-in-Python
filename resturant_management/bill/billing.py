
from resturant_management.bill.generate_bill import Generate_bill
from resturant_management.bill.delete_bill import Delete_bill
from resturant_management.bill.search_bill import Search_bill
from resturant_management.bill.update_bill import Update_bill
from resturant_management.bill.show_bills import Show_bills


class Bill_menu:

    def bill_menu(self, email, role):

        print("Email:", email)
        print("Role:", role)

        while True:

            print("\n========== BILL MANAGEMENT ==========")

            if role == "admin":

                print("1 : Generate Customer Bill")
                print("2 : Search Customer Bill")
                print("3 : Update Customer Bill")
                print("4 : Delete Customer Bill")
                print("5 : Show All Bills")
                print("6 : Logout")

            elif role == "staff member":

                print("1 : Generate Customer Bill")
                print("2 : Search Customer Bill")
                print("3 : Logout")

            else:
                print("Invalid role!")
                break

            ch = input("Enter choice : ")

            if not ch.isdigit():
                print("Invalid choice")
                continue

            choice = int(ch)

            if role == "admin":

                if choice == 1:
                    ob = Generate_bill()
                    ob.generate_bill(email)

                elif choice == 2:
                    ob = Search_bill()
                    ob.search_bill()

                elif choice == 3:
                    ob = Update_bill()
                    ob.update_bill()

                elif choice == 4:
                    ob = Delete_bill()
                    ob.delete_bill()

                elif choice == 5:
                    ob = Show_bills()
                    ob.show_bills(email, role)

                elif choice == 6:
                    print("Bill Management Logout")
                    break

                else:
                    print("Invalid choice")

            elif role == "staff member":

                if choice == 1:
                    ob = Generate_bill()
                    ob.generate_bill(email)

                elif choice == 2:
                    ob = Search_bill()
                    ob.search_bill()
                elif choice == 3:
                    print("Staff Logout")
                    break

                else:
                    print("Invalid choice")


# ob = Bill_menu()
# ob.bill_menu("ibra@gmail.com", "admin")