from resturant_management.menu_card.add_menu import Add_menu
from resturant_management.menu_card.delete_menu import Delete_menu
from resturant_management.menu_card.search_menu import Search_menu
from resturant_management.menu_card.update_menu import Update_menu
from resturant_management.menu_card.show_menu import Show_menu


class Food_menu:

    def food_menu(self, email, role):
        try:

            print("Email:", email)
            print("Role:", role)

            while True:

                print("\n========== FOOD MANAGEMENT ==========")

                if role == "admin":

                    print("1 : Add Food")
                    print("2 : Search Food")
                    print("3 : Update Food")
                    print("4 : Delete Food")
                    print("5 : Show Menu Details")
                    print("6 : Logout")

                elif role == "staff member":

                    print("1 : Search Food")
                    print("2 : Show Menu Details")
                    print("3 : Logout")

                else:
                    print("Invalid role!")
                    break

                ch = input("enter choice : ")

                if not ch.isdigit():
                    print("invalid choice")
                    continue

                choice = int(ch)

                if role == "admin":

                    if choice == 1:
                        ob = Add_menu()
                        ob.add_menu()

                    elif choice == 2:
                        ob = Search_menu()
                        ob.search_menu()

                    elif choice == 3:
                        ob = Update_menu()
                        ob.update_menu()

                    elif choice == 4:
                        ob = Delete_menu()
                        ob.delete_menu()

                    elif choice == 5:
                        ob = Show_menu()
                        ob.show_menu()

                    elif choice == 6:
                        print("Food Management Logout")
                        break

                    else:
                        print("invalid choice:")

                elif role == "staff member":

                    if choice == 1:
                        ob = Search_menu()
                        ob.search_menu()

                    elif choice == 2:
                        ob = Show_menu()
                        ob.show_menu()

                    elif choice == 3:
                        print("Food Management Logout")
                        break

                    else:
                        print("access denied! you have no permission, only admin has permission :")

        except Exception as e:
            print("error : e")
        
# if __name__ == "__main__":

#     ob = Food_menu()
#     ob.food_menu("yesna@gmail.com", "admin")