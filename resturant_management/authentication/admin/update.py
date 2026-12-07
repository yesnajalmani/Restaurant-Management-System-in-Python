import json
import datetime
import os
import getpass
path=r"C:\Users\hp\OneDrive\Pictures\Desktop\project python\resturant_management\json\staff.json"
path1=os.path.join(path)

class Update:

    def update(self):
        try:
            with open(path1,"r+") as file:
                data=json.load(file)

                while True:
                    print("======================")
                    print("1 : name")
                    print("2 : number")
                    print("3 : email")
                    print("4 : password")
                    print("5 : exit")

                    ch = input("enter choice : ")

                    if not ch.isdigit():
                        print("invalid choice! please enter number")
                        continue

                    choice = int(ch)

                    if choice == 1:

                        email = input("enter email for verification : ")
                        found = False

                        for i in data:

                            if i["email"] == email:

                                found = True

                                name1 = input("enter current name : ")
                                name2 = input("enter new name : ")

                                if i["name"] == name1:
                                    if len(name2) >= 3 and name2.replace(" ", "").isalpha():

                                        i["name"] = name2

                                        with open(path1, "w") as file:
                                            json.dump(data, file, indent=4)

                                        print("save name successfully")

                                    else:
                                        print("name not found")

                                    
                                else:
                                    print("invalid name")
                                break

                        if not found:
                            print("email verification failed!")
                            
                    elif choice == 2:

                        email = input("enter email for verification : ")
                        found = False

                        for i in data:

                            if i["email"] == email:

                                found = True

                                num1 = input("enter current number : ")
                                num2 = input("enter new number : ")

                                if len(num2) == 10 and num2.isdigit():

                                    if i["contact_number"] == num1:

                                        i["contact_number"] = num2

                                        with open(path1, "w") as file:
                                            json.dump(data, file, indent=4)

                                        print("save number successfully")

                                    else:
                                        print("number not found")

                                else:
                                    print("invalid number")

                                break

                        if not found:
                            print("email verification failed!")
                                                        

                    elif choice == 3:

                        email = input("enter email for verification : ")
                        found = False

                        for i in data:

                            if i["email"] == email:

                                found = True

                                email1 = input("enter current email : ")
                                email2 = input("enter new email : ")

                                if i["email"] == email1:

                                    if email2.count("@") == 1 and email2.endswith(".com") and " " not in email2:

                                        duplicate = False

                                        for j in data:
                                            if j["email"].lower() == email2.lower():
                                                duplicate = True
                                                break

                                        if not duplicate:

                                            i["email"] = email2

                                            with open(path1, "w") as file:
                                                json.dump(data, file, indent=4)

                                            print("save email successfully")

                                        else:
                                            print("email already registered")

                                    else:
                                        print("invalid email")

                                else:
                                    print("email not found")

                                break

                        if not found:
                            print("email verification failed!")
                    elif choice == 4:

                        email = input("enter email for verification : ")
                        found = False

                        for i in data:

                            if i["email"] == email:

                                found = True

                                password1 = getpass.getpass("enter current password : ")
                                password2 = getpass.getpass("enter new password : ")

                                if i["password"] == password1:

                                    if len(password2) >= 4 and password2.isalnum():

                                        i["password"] = password2

                                        with open(path1, "w") as file:
                                            json.dump(data, file, indent=4)

                                        print("save password successfully")

                                    else:
                                        print("invalid new password")

                                else:
                                    print("password not found")

                                break

                        if not found:
                            print("email verification failed!")
                                                

                    elif choice==5:
                        print("---exit--") 
                        break


                                    
                    else:
                        print("invalid choice")
                update_time = datetime.datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")
                
                print(update_time)
                
            
                while True:
                    print("\n1 : update again")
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
                        
        except Exception as e:
            print("error : ",e)