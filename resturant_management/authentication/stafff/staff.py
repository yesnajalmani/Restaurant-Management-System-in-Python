import json
import uuid
import datetime
import os
import stdiomask

path=r"C:\Users\hp\OneDrive\Pictures\Desktop\project python\resturant_management\json\staff.json"
# path1=os.path.join(path)



try:
    with open(path, "r") as file:
        data = json.load(file)


except Exception as e:
    print("Error:", e)
    data = []

class Staff():
    def staff(self):
        try:
            if len(data) >= 20 :
                print("staff already registered, only 20 staff members allowed")
                return
        
            print("----start staff registration---")
            count = len(data) + 1
            while True:
                
                self.name=input("enter your name : ")
                if len(self.name)>=3 and self.name.replace(" ", "").isalpha():
                    break
                else:
                    with open("resturant_management/log/error.log", "a") as file:
                        file.write(f"[{datetime.datetime.now()}] [ERROR] - invalid name - {self.name}\n")
                    print("invalid name")

            
            self.uuid = int(uuid.uuid4().hex[:4],16)
            
            while True:
                self.age=input("enter your age : ")
                if self.age.isdigit() and 18 <= int(self.age) <= 60:
                    break        
                else:
                    with open("resturant_management/log/error.log", "a") as file:
                        file.write(f"[{datetime.datetime.now()}] [ERROR] - invalid age - {self.age}\n")
                    print("not exist age")  

            while True:
                self.contact_number=input("enter your number :")
                if len(self.contact_number)==10 and self.contact_number.isdigit():
                    break
                else:
                    with open("resturant_management/log/error.log", "a") as file:
                        file.write(f"[{datetime.datetime.now()}] [ERROR] - invalid number - {self.contact_number}\n")
                    print("incorrect number , please try again")
                                
            
            while True:
                self.email = input("enter your email : ")

                if self.email.count("@") == 1 and self.email.endswith(".com") and " " not in self.email:

                    email_exist = False

                    for i in data:
                        if i.get("email", "").lower() == self.email.lower():
                            email_exist = True
                            break

                    if email_exist:
                        print("Email already registered. Please enter another email.")
                        continue

                    else:
                        break

                else:
                    with open("resturant_management/log/error.log", "a") as file:
                        file.write(f"[{datetime.datetime.now()}] [ERROR] - invalid email - {self.email}\n")

                    print("invalid email")       
            while True:
                self.password=stdiomask.getpass("enter your password : ",mask="*")
                if len(self.password)>=4 and self.password.isalnum():
                    break
                else:
                    with open("resturant_management/log/error.log", "a") as file:
                        file.write(f"[{datetime.datetime.now()}] [ERROR] - invalid password - {self.password}\n")
                    print("incorrect password , please try again") 
            while True:
                self.confirm_password = stdiomask.getpass("enter your confirm password : ",mask="*")

                if self.password == self.confirm_password:
                    break

                else:
                    with open("resturant_management/log/error.log", "a") as file:
                        file.write(f"[{datetime.datetime.now()}] [ERROR] - password not matched\n")

                    print("password does not match, please try again")   


            while True:
                self.experience=input("enter your working experience : ") 
                if self.experience.replace(" ", "").isalnum():
                    break
                else:
                    with open("resturant_management/log/error.log", "a") as file:
                        file.write(f"[{datetime.datetime.now()}] [ERROR] - invalid experience  - {self.experience}\n")
                    print("incorrect  , please try again")  


                    
            self.signup_time = datetime.datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")
            now = datetime.datetime.now()
            print(now)
            
        
            
                    
            user = {
                "SR.NO":count,
                "uuid": self.uuid,
                "name": self.name,       
                "age": self.age,
                "contact_number":self.contact_number,
                "email": self.email,
                "password": self.password,            
                "experience":self.experience,
                "role":"staff member",
                "signup_time": self.signup_time,
            }
            data.append(user)
            # user=[]
            with open(path, "w") as file:
                json.dump(data, file, indent=4)

            
            print(" successfully staff registration ")
        except Exception as e:
            print("Something went wrong:", e)
# ob=Staff()
# ob.staff()    
