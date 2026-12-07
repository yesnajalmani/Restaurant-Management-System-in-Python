from resturant_management.table_booking.add_table import Table_booking
from resturant_management.table_booking.delete_table import Delete_customer
from resturant_management.table_booking.search_table import Search_table
from resturant_management.table_booking.update_table import Update_table
from resturant_management.table_booking.show_table import Show_table


class Table_menu:

    def table_menu(self, email, role):
        try:

            print("Email:", email)
            print("Role:", role)

            while True:

                print("\n========== TABLE MANAGEMENT ==========")

                if role == "admin" or role == "staff member":

                    print("1 : Add Table Booking")
                    print("2 : Search Table Booking")
                    print("3 : Update Table Booking")
                    print("4 : Delete Table Booking")
                    print("5 : Show Table Booking")
                    print("6 : Logout")

                else:
                    print("Invalid role!")
                    break

                ch = input("enter choice : ")

                if not ch.isdigit():
                    print("invalid choice")
                    continue

                choice = int(ch)

                if choice == 1:
                    ob = Table_booking()
                    ob.table_booking(email)

                elif choice == 2:
                    ob = Search_table()
                    ob.search_table()

                elif choice == 3:
                    ob = Update_table()
                    ob.update_table()

                elif choice == 4:
                    ob = Delete_customer()
                    ob.delete_customer()

                elif choice == 5:
                    ob = Show_table()
                    ob.show_table()

                elif choice == 6:
                    print(role, "Table Management Logout")
                    break

                else:
                    print("invalid choice")

        except Exception as e:
            print("error : e")
        
# if __name__ == "__main__":

#     ob = Table_menu()
#     ob.table_menu("ibra@gmail.com", "admin")