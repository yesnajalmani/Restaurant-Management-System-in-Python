
import json
import datetime
import os
import uuid
import getpass

admin_path = r"C:\Users\hp\OneDrive\Pictures\Desktop\project python\resturant_management\json\admin.json"

path = r"C:\Users\hp\OneDrive\Pictures\Desktop\project python\resturant_management\json\menu.json"


class Add_menu:

    def add_menu(self, email):
        try:
            with open(admin_path, "r") as file:
                admin_data = json.load(file)

            if os.path.exists(path):

                with open(path, "r") as file:
                    data = json.load(file)

            else:
                data = {
                    "fast_food": [],
                    "non_veg_dishes": [],
                    "veg_dishes": [],
                    "roti_paratha": [],
                    "deserts": [],
                    "drinks": []
                }

        except Exception as e:
            print("Something went wrong:", e)
            return
        try:

            print("===========: add food items in menu :===========")

            while True:

                verify_email = input("enter admin email for verification : ")

                found = False

                for i in admin_data:

                    if i["email"] == verify_email and i["email"] == email:
                        found = True
                        break

                if found:
                    break

                else:
                    with open("resturant_management/log/error.log", "a") as file:
                        file.write(f"[{datetime.datetime.now()}] [ERROR] - invalid email - {verify_email}\n")

                    print("Email verification failed! Please enter again.")

            while True:

                verify_password = getpass.getpass("enter password for verification : ")

                found = False

                for i in admin_data:

                    if i["password"] == verify_password and i["email"] == email:
                        found = True
                        break

                if found:
                    break

                else:
                    with open("resturant_management/log/error.log", "a") as file:
                        file.write(f"[{datetime.datetime.now()}] [ERROR] - invalid password\n")

                    print("password verification failed! Please enter again.")

            while True:

                print("===============add menu================")
                print("1. fast_food")
                print("2. non_veg_dishes")
                print("3. veg_dishes")
                print("4. roti")
                print("5. deserts")
                print("6. drinks")
                print("7. Exit")

                choice = input("Enter category choice: ")

                if choice == "1":
                    category = "fast_food"

                elif choice == "2":
                    category = "non_veg_dishes"

                elif choice == "3":
                    category = "veg_dishes"

                elif choice == "4":
                    category = "roti_paratha"

                elif choice == "5":
                    category = "deserts"

                elif choice == "6":
                    category = "drinks"

                elif choice == "7":
                    print("----======exit=======----")
                    break

                else:
                    print("Invalid choice!")
                    continue
                while True:

                    self.item_name = input("enter item name : ")

                    if len(self.item_name) >= 3 and self.item_name.replace(" ", "").isalpha():

                        found = False

                        for cat in data:
                            for i in data[cat]:

                                if i["item_name"].lower() == self.item_name.lower():
                                    found = True
                                    break

                            if found:
                                break

                        if found:
                            print("Item already exist!")
                            continue

                        else:
                            break

                    else:
                        with open("resturant_management/log/error.log", "a") as file:
                            file.write(f"[{datetime.datetime.now()}] [ERROR] - invalid item_name - {self.item_name}\n")

                        print("invalid item name")

                while True:

                    self.half_price = input("enter your item half price : ")

                    if self.half_price.isdigit() and int(self.half_price) > 0:
                        break

                    else:
                        with open("resturant_management/log/error.log", "a") as file:
                            file.write(f"[{datetime.datetime.now()}] [ERROR] - invalid half price - {self.half_price}\n")

                        print("invalid item half price")

                while True:

                    self.full_price = input("enter your item full price : ")

                    if self.full_price.isdigit() and int(self.full_price)  >= int(self.half_price):
                        break

                    else:
                        with open("resturant_management/log/error.log", "a") as file:
                            file.write(f"[{datetime.datetime.now()}] [ERROR] - invalid full price - {self.full_price}\n")

                        print("full price cannot be less than half price")

                while True:

                    self.uuid = int(uuid.uuid4().hex[:4], 16)

                    found = False

                    for cat in data:
                        for i in data[cat]:

                            if int(i["item_id"]) == self.uuid:
                                found = True
                                break

                        if found:
                            break

                    if not found:
                        break

                
                add_time = datetime.datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")
                count = len(data[category])
                count += 1
                
                menu_item = {
                    "s.no": count,
                    "item_id": self.uuid,
                    "item_name": self.item_name,
                    "item_half_price": int(self.half_price),
                    "item_full_price": int(self.full_price),
                    "category": category,
                    "add_time": add_time
                }

                data[category].append(menu_item)

                with open(path, "w") as file:
                    json.dump(data, file, indent=4)

                print("data save successfully")
        except Exception as e:
            print("something wents wrong : ",e)
        try:
            while True:

                print("\n1 : add again")
                print("2 : back to menu")

                choice = input("enter choice : ")

                if choice == "1":
                    break

                elif choice == "2":
                    return

                else:
                    print("invalid choice")
        except Exception as e:
            print("error : ",e)
            


# ob = Add_menu()
# ob.add_menu("yesna@gmail.com")