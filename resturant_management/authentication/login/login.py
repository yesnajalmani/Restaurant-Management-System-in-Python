import json
import os
import stdiomask
path = r"C:\Users\hp\OneDrive\Pictures\Desktop\project python\resturant_management\json\staff.json"
path_1 = r"C:\Users\hp\OneDrive\Pictures\Desktop\project python\resturant_management\json\admin.json"


class Login:

    def admin_login(self):
        try:
            if os.path.exists(path_1):
                with open(path_1, "r") as file:
                    data = json.load(file)
                while True:
                    email = input("Enter admin email: ")
                    if email == "":
                        print("Email cannot be empty")
                        continue
                    for i in data:
                        if i["email"] == email and i["role"] == "admin":
                            while True:
                                password = stdiomask.getpass("enter admin password : ",mask="*")
                                if password == "":
                                    print("Password cannot be empty")
                                    continue
                                if i["password"] == password:
                                    print("----- Admin login successful -----")
                                    return i
                                else:
                                    print("Invalid admin password")
                                    return None
                    print("Invalid admin email")
            else:
                print("Admin file not found")
                return None
        except Exception as e:
            print("error : e")
    def staff_login(self):
        try:
            if os.path.exists(path):
                with open(path, "r") as file:
                    data = json.load(file)
                while True:
                    email = input("Enter staff email: ")
                    if email == "":
                        print("Email cannot be empty")
                        continue
                    for i in data:
                        if i["email"] == email and i["role"] == "staff member":
                            while True:
                                password = stdiomask.getpass("enter staff password : ",mask="*")
                                if password == "":
                                    print("Password cannot be empty")
                                    continue
                                if i["password"] == password:
                                    print("----- Staff login successful -----")
                                    return i
                                else:
                                    print("Invalid staff password")
                                    return None            
                    print("Invalid staff email")
            else:
                print("Staff file not found")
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
