from resturant_management.authentication.stafff.add import Add
from resturant_management.authentication.stafff.delete import Delete
from resturant_management.authentication.stafff.search import Search
from resturant_management.authentication.stafff.update import Update
from resturant_management.authentication.stafff.show import Show
from resturant_management.authentication.stafff.staff import Staff

class Staff_Menu:
    def staff_menu(self,email,role):
        try:
            while True:
                    print("===========:", role, "menu :============")
                    if role=="admin":
                        print("===========:staff management :============")
                        print("1 : add new staff member")
                        print("2 : add staff extra details")
                        print("3 : search")
                        print("4 : update")
                        print("5 : delete")  
                        print("6 : show staff members details")
                        print("7 : logout")
                        ch = input("enter choice : ")

                        if not ch.isdigit():
                            print("invalid choice")
                            continue

                        choice = int(ch)
                        if choice==1:
                            ob=Staff()
                            ob.staff()
                        elif choice==2:
                            ob=Add()
                            ob.add()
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
        except Exception as e:
            print("error : e")
        
# ob=Staff_Menu()
# ob.staff_menu