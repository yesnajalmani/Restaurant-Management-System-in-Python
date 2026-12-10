import json
import datetime
import os


path = r"C:\Users\hp\OneDrive\Pictures\Desktop\project python\resturant_management\json\staff.json"

path1 = os.path.join(path)


class Add:
    def add(self):
        try:
            with open(path1, "r") as file:
                data = json.load(file)
            while True:
                print("\n===========: ADD EXTRA DETAILS :===========")
            
                email = input("Enter staff email : ").strip()

                found = False

                for i in data:
                    if i["email"].lower() == email.lower():
                        found = True
                        staff = i
                        break

                if not found:
                    print("Staff email not found!")
                else:

                    address = input("Enter address : ").strip()
                    while True:
                        another_number=input("enter second/other number : ")
                        if another_number.isdigit() and len(another_number) == 10:             
                            break
                        else:
                            print("invalid number")
                    
                    while True:

                        qualification = input("enter how many qualification :-")

                        if qualification.isdigit() and int(qualification) > 0:
                            qualification = int(qualification)
                            break

                        else:
                            print("invalid qualification")

                    dic = {}
                    dic["qualification"] = []

                    for j in range(qualification):

                        q = input(f"Enter qualification {j+1} : ")

                        dic["qualification"].append(q)

                        # print(dic["qualification"])
                    

                    add_time = datetime.datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")

                    
                    staff.update({
                        "address": address,
                        "number": another_number,
                        "qualification": dic["qualification"],
                        "add_time": add_time
                    })
                    
                    with open(path1,"w") as file:
                        json.dump(data,file,indent=4)
                    print("\nData save successfully!")
                    
                while True:
                    print("\n1 : add again")
                    print("2 : back to menu")

                    choice = input("enter choice : ")

                    if choice == "1":
                        break

                    elif choice == "2":
                        print("Back to Menu")
                        return

                    else:
                        print("invalid choice")
        except Exception as e:
            print("Something went wrong:", e)


# ob=Add()
# ob.add()
                        