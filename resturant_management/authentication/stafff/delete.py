import json
import datetime
import os
import stdiomask
path=r"C:\Users\hp\OneDrive\Pictures\Desktop\project python\resturant_management\json\staff.json"
path1=os.path.join(path)


class Delete:
    def delete(self):
            try:
                while True:
                    with open(path1,"r") as file:
                        data=json.load(file)
                    
                    email = input("enter email : ")
                    password = stdiomask.getpass("enter password : ",mask="*")
                    if email == "" or password == "":
                        print("email and password cannot be empty")
                    else:  
                        found=False
                        for i in data:
                            if i["email"] == email and i["password"] == password:
                                data.remove(i)
                                for index, j in enumerate(data, start=1):
                                    j["SR.NO"] = index
                                found = True
                                break
                        if found:
                            with open(path1,'w') as file:
                                json.dump(data,file,indent=4)
                            print("delete data successfully")
                            delete_time = datetime.datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")
                                        
                            print(delete_time)
                        else:
                            print("data not found")
                    
                    while True:
                        print("\n1 : delete again")
                        print("2 : back to menu")

                        
                        choice = input("enter choice : ")

                        if choice == "1":
                            break
                        elif choice == "2":
                            return
                        else:
                            print("invalid choice")
            except Exception as e :
                print("error : ",e)
# ob=Delete()
# ob.delete()


