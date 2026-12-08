from resturant_management.authentication.stafff.add import Add
from resturant_management.authentication.stafff.delete import Delete
from resturant_management.authentication.stafff.search import Search
from resturant_management.authentication.stafff.update import Update
from login.login import Login
from admin.admin import Admin
from stafff.staff import Staff
from resturant_management.authentication.stafff.show import Show



class Menu:
    def menu(self,email,role):  
        try: 
            while True:
                print("===========:", role, "menu :============")
                if role=="admin":
                    print("1 : add new staff member")
                    print("2 : add staff extra details")
                    print("3 : search")
                    print("4 : update")
                    print("5 : delete")  
                    print("6 : show staff members details")
                    print("7 : logout")


                
                elif role == "staff member":
                    print("1 : search")
                    print("2 : logout")
            
                ch = input("enter choice : ")

                if not ch.isdigit():
                    print("invalid choice")
                    continue

                choice = int(ch)

                if role=="admin":
                    if choice==1:
                        ob=Staff()
                        ob.staff()
                    elif choice==2:
                        ob=Add()
                        ob.add(email)
                    elif choice==3:
                        ob=Search()
                        ob.search()
                    elif choice==4:
                        ob=Update()
                        ob.update()
                    elif choice==5:
                        ob=Delete()
                        ob.delete()
                    elif choice==6:
                        ob=Show()
                        ob.show_staff()
                                    
                    elif choice==7:
                        print("admin logout")
                        break
                    else:
                        print("invalid choice:")
                        


                elif role == "staff member":
                    if choice == 1:
                        ob = Search()
                        ob.search()

                    elif choice == 2:
                        print("staff logout")
                        break

                    else:
                        print("access denied! you have no permission, only admin has permission :")
        except Exception as e:
            print("error : e")
        
# ob=Menu()
# ob.menu()
while True:

    print("\n========== MAIN MENU ==========")
    print("1 : Admin Sign In")
    print("2 : Staff Sign In")
    print("3 : Staff Registration")
    print("4 : Exit")

    ch = input("Enter choice: ")

    if not ch.isdigit():
        print("Invalid choice")
        continue

    choice = int(ch)

    if choice == 1:

        ob = Login()
        user = ob.login("admin")

        if user:
            email = user["email"]
            role = user["role"]

            print("Welcome Admin")

            ob = Menu()
            ob.menu(email, role)

    elif choice == 2:

        ob = Login()
        user = ob.login("staff member")

        if user:
            email = user["email"]
            role = user["role"]

            print("Welcome Staff Member")

            ob = Menu()
            ob.menu(email, role)

    elif choice == 3:

        print("\n====== STAFF REGISTRATION ======")

        ob = Staff()
        ob.staff()

    elif choice == 4:

        print("Thank you! Exit successful.")
        break

    else:
        print("Invalid choice")







