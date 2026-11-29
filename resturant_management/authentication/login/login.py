# import json
# import os
# path=r"C:\Users\hp\OneDrive\Pictures\Desktop\project python\resturant_management\json\staff.json"
# path_1=r"C:\Users\hp\OneDrive\Pictures\Desktop\project python\resturant_management\json\admin.json"
# path1=os.path.join(path)
# class Login:
    # def login(self):
    #     while True:
    #         email=input("enter your email : ")
    #         password=input("enter your password : ") 
    #         if email == "" or password == "":
    #             print("email and password cannot be empty")
    #             continue
    #         found=False
    #         for p in [path, path_1]:
    #              if os.path.exists(p):
    #                 with open(p,"r") as file:
    #                     data=json.load(file)
            
                
    #                 for i in data:
    #                     if "email" in i and "password" in i:
    #                         if i["email"]==email and i["password"]==password:
                                
                                
    #                             if i["role"] == "admin":
    #                                 print("----- Admin login successful -----")

    #                             elif i["role"] == "staff member":
    #                                 # print(i)
    #                                 print("----- Staff login successful -----")
    #                             found=True
    #                             return i
                                
    #                             # break
    #         if not found:              
            
    #             print("invalid email or password:")





    
import json
import os

path = r"C:\Users\hp\OneDrive\Pictures\Desktop\project python\resturant_management\json\staff.json"
path_1 = r"C:\Users\hp\OneDrive\Pictures\Desktop\project python\resturant_management\json\admin.json"


class Login:

    def admin_login(self):

        email = input("Enter admin email: ")
        password = input("Enter admin password: ")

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


    def staff_login(self):

        email = input("Enter staff email: ")
        password = input("Enter staff password: ")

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


    def login(self):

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

        
# ob=Login()
# ob.admin_login()
# ob.staff_login()
