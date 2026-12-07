import json
import os
import stdiomask
path = r"C:\Users\hp\OneDrive\Pictures\Desktop\project python\resturant_management\json\staff.json"
path_1 = r"C:\Users\hp\OneDrive\Pictures\Desktop\project python\resturant_management\json\admin.json"


class Login:

    def admin_login(self):
        try:

            email = input("Enter admin email: ")
            password = stdiomask.getpass("enter admin password : ",mask="*")

            if email == "" or password == "":
                print("Email and password cannot be empty")
                return None

            if os.path.exists(path_1):

                with open(path_1, "r") as file:
                    data = json.load(file)

                for i in data:

                    if i["email"] == email and i["password"] == password:

                        if i["role"] == "admin":
                            print("----- Admin login successful -----")
                            return i

            print("Invalid admin email or password")
            return None
        except Exception as e:
            print("error : e")

    def staff_login(self):
        try:

            email = input("Enter staff email: ")
            password = stdiomask.getpass("enter staff password : ",mask="*")

            if email == "" or password == "":
                print("Email and password cannot be empty")
                return None

            if os.path.exists(path):

                with open(path, "r") as file:
                    data = json.load(file)

                for i in data:

                    if i["email"] == email and i["password"] == password:

                        if i["role"] == "staff member":
                            print("----- Staff login successful -----")
                            return i

            print("Invalid staff email or password")
            return None
        except Exception as e:
            print("error : e")
        

    def login(self):
        try:

            print("\n1. Admin Login")
            print("2. Staff Login")

            choice = input("Enter your choice: ")

            if choice == "1":
                return self.admin_login()

            elif choice == "2":
                return self.staff_login()

            else:
                print("Invalid choice")
                return None
        except Exception as e:
            print("error : e")
        
        
# ob=Login()
# ob.admin_login()
# ob.staff_login()
