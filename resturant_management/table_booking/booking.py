
# from resturant_management.table_booking.add_table import Table_booking
# from resturant_management.table_booking.delete_table import Delete_customer
# from resturant_management.table_booking.search_table import Search_table
# from resturant_management.table_booking.update_table import Update_table
# from resturant_management.table_booking.show_table import Show_table


# class Table_menu:

#     def table_menu(self, email, role):

#         print("Email:", email)
#         print("Role:", role)

#         while True:

#             print("\n========== TABLE MANAGEMENT ==========")

#             if role == "admin":

#                 print("1 : Add Table Booking")
#                 print("2 : Search Table Booking")
#                 print("3 : Update Table Booking")
#                 print("4 : Delete Table Booking")
#                 print("5 : Show Table Details")
#                 print("6 : Logout")

#             elif role == "staff member":

#                 print("1 : Search Table Booking")
#                 print("2 : Show Table Details")
#                 print("3 : Logout")

#             else:
#                 print("Invalid role!")
#                 break

#             ch = input("enter choice : ")

#             if not ch.isdigit():
#                 print("invalid choice")
#                 continue

#             choice = int(ch)

#             if role == "admin":

#                 if choice == 1:
#                     ob = Table_booking()
#                     ob.table_booking(email)

#                 elif choice == 2:
#                     ob = Search_table()
#                     ob.search_table()

#                 elif choice == 3:
#                     ob = Update_table()
#                     ob.update_table()

#                 elif choice == 4:
#                     ob = Delete_customer()
#                     ob.delete_customer()

#                 elif choice == 5:
#                     ob = Show_table()
#                     ob.show_table()

#                 elif choice == 6:
#                     print("Table Management Logout")
#                     break

#                 else:
#                     print("invalid choice")

#             elif role == "staff member":

#                 if choice == 1:
#                     ob = Search_table()
#                     ob.search_table()

#                 elif choice == 2:
#                     ob = Show_table()
#                     ob.show_table()

#                 elif choice == 3:
#                     print("staff logout")
#                     break

#                 else:
#                     print("access denied! you have no permission, only admin has permission :")


# if __name__ == "__main__":

#     ob = Table_menu()
#     ob.table_menu("ibra@gmail.com", "admin")









from resturant_management.table_booking.add_table import Table_booking
from resturant_management.table_booking.delete_table import Delete_customer
from resturant_management.table_booking.search_table import Search_table
from resturant_management.table_booking.update_table import Update_table
from resturant_management.table_booking.show_table import Show_table


class Table_menu:

    def table_menu(self, email, role):

        print("Email:", email)
        print("Role:", role)

        while True:

            print("\n========== TABLE MANAGEMENT ==========")

            if role == "admin" or role == "staff member":

                print("1 : Add Table Booking")
                print("2 : Search Table Booking")
                print("3 : Update Table Booking")
                print("4 : Delete Table Booking")
                print("5 : Show Table Details")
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


# if __name__ == "__main__":

#     ob = Table_menu()
#     ob.table_menu("ibra@gmail.com", "admin")