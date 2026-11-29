import json
import os
import getpass
path=r"C:\Users\hp\OneDrive\Pictures\Desktop\project python\resturant_management\json\staff.json"
path1=os.path.join(path)



class Search:
    def search(self):
        with open(path1,"r") as file:
            data=json.load(file)
            
        while True:
            print("=========: search data :=========")
            email = input("enter email : ")
            password = getpass.getpass("Enter password : ")
            found=False

            for i in data:
                if i["email"] == email and i["password"] == password:

                    print("Name:", i["name"])
                    print("UUID:", i["uuid"])
                    print("Age:", i["age"])
                    print("Contact Number:", i["contact_number"])
                    print("Email:", i["email"])
                    print("Experience:", i["experience"])
                    print("Address:", i.get("address", "Not added"))
                    print("Qualification:", i.get("qualification", "Not added"))

                    found = True
                    break
            if not found:
                print("------data not found-----")

            print("\n1 : search again")
            print("2 : back to menu")

            
            ch = input("enter choice : ")

            if not ch.isdigit():
                print("invalid choice! please enter number")
                continue

            choice = int(ch)

            if choice == 1:
                break
            elif choice == 2:
                return
            else:
                print("invalid choice")
               
# ob=Search()
# ob.search()