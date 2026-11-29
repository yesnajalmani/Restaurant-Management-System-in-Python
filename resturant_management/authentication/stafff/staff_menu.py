from resturant_management.authentication.admin.add import Add
from resturant_management.authentication.admin.delete import Delete
from resturant_management.authentication.admin.search import Search
from resturant_management.authentication.admin.update import Update
from resturant_management.authentication.admin.show import Show


class Staff_Menu:
    def staff_menu(self,email,role):
        while True:
                print("===========:", role, "menu :============")
                if role=="admin":
                    print("===========:staff management :============")
                    print("1 : add")
                    print("2 : search")
                    print("3 : update")
                    print("4 : delete")  
                    print("5 : show staff members details")
                    print("6 : logout")
                    ch = input("enter choice : ")

                    if not ch.isdigit():
                        print("invalid choice")
                        continue

                    choice = int(ch)
                    
                    if choice==1:
                        ob=Add()
                        ob.add(email)
                    elif choice==2:
                        ob=Search()
                        ob.search()
                    elif choice==3:
                        ob=Update()
                        ob.update()
                    elif choice==4:
                        ob=Delete()
                        ob.delete()
                    elif choice==5:
                        ob=Show()
                        ob.show_staff()
                                    
                    elif choice==6:
                        print("admin logout")
                        break
                    else:
                        print("invalid choice:")

# ob=Staff_Menu()
# ob.staff_menu