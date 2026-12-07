import json
import os

path=r"C:\Users\hp\OneDrive\Pictures\Desktop\project python\resturant_management\json\staff.json"
path1=os.path.join(path)



class Search:
    def search(self):
        try:
            with open(path1,"r") as file:
                data=json.load(file)
                
            while True:
                print("\n" + "=" * 100)
                print(" " * 38 + "💫 SEARCH STAFF 💫")
                print("=" * 100)

                email = input("Enter email : ").strip()
                if not email:
                    print("Email cannot be empty")
                    continue

                found = False              
                for i in data:
                    if i["email"].lower() == email.lower():
                        print("\n" + "=" * 150)
                        print(" " * 65 + "💫 STAFF DETAILS 💫")
                        print("=" * 150)

                        print(f"{'Name':<20}"
                            f"{'UUID':<12}"
                            f"{'Age':<8}"
                            f"{'Contact Number':<18}"
                            f"{'Email':<30}"
                            f"{'Experience':<15}"
                            f"{'Address':<25}"
                            f"{'Qualification':<25}")

                        print("-" * 150)

                        qualification = i.get("qualification", [])

                        if isinstance(qualification, list):
                            qualification = ", ".join(qualification) if qualification else "Not added"

                        print(f"{i['name']:<20}"
                            f"{i['uuid']:<12}"
                            f"{i['age']:<8}"
                            f"{i['contact_number']:<18}"
                            f"{i['email']:<30}"
                            f"{i['experience']:<15}"
                            f"{i.get('address', 'Not added'):<25}"
                            f"{qualification:<25}")

                        print("=" * 150)

                        found = True
                        break
                if not found:
                    print("\n------ Staff data not found ------")
                while True:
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
                        print("Back to Menu")
                        return
                    else:
                        print("invalid choice")
        except Exception as e:
            print("Something went wrong:", e)
# ob=Search()
# ob.search()