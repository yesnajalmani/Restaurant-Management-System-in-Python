
from resturant_management.order.add_order import Add_order
from resturant_management.order.delete_order import Delete_order
from resturant_management.order.search_order import Search_order
from resturant_management.order.update_order import Update_order
from resturant_management.order.show_order import Show_order


class Order_menu:

    def order_menu(self, email, role):
        try:
            print("Email:", email)
            print("Role:", role)

            while True:

                print("\n========== ORDER MANAGEMENT ==========")

                if role == "admin":

                    print("1 : Take Customer Order")
                    print("2 : Search Customer Order")
                    print("3 : Update Customer Order")
                    print("4 : Delete Customer Order")
                    print("5 : Show All Orders")
                    print("6 : Logout")

                elif role == "staff member":

                    print("1 : Take Customer Order")
                    print("2 : Search Customer Order")
                    print("3 : Show All Orders")
                    print("4 : Logout")

                ch = input("enter choice : ")

                if not ch.isdigit():
                    print("invalid choice")
                    continue

                choice = int(ch)

                if role == "admin":

                    if choice == 1:
                        ob = Add_order()
                        ob.add_order(email)

                    elif choice == 2:
                        ob = Search_order()
                        ob.search_order()

                    elif choice == 3:
                        ob = Update_order()
                        ob.update_order()

                    elif choice == 4:
                        ob = Delete_order()
                        ob.delete_order()

                                    
                    elif choice == 5:
                        ob = Show_order()
                        ob.show_order()

                    elif choice == 6:
                        print("Order Management Logout")
                        break

                    else:
                        print("invalid choice")

                elif role == "staff member":

                    if choice == 1:
                        ob = Add_order()
                        ob.add_order(email)

                    elif choice == 2:
                        ob = Search_order()
                        ob.search_order()

                    elif choice == 3:
                        ob = Show_order()
                        ob.show_order(email,role)

                    elif choice == 4:
                        print("staff logout")
                        break

                    else:
                        print("access denied! you have no permission, only admin has permission :")
        except Exception as e:
            print("error : e")
        

# if __name__ == "__main__":

#     ob = Order_menu()
#     ob.order_menu("ibra@gmail.com", "admin")