import json
import datetime
import os

path = r"C:\Users\hp\OneDrive\Pictures\Desktop\project python\resturant_management\json\menu.json"
path1 = os.path.join(path)


class Update_menu:

    def update_menu(self):
        try:
            with open(path1, "r") as file:
                data = json.load(file)

        except Exception as e:
            print("Menu file not found!", e)
            return

        try:

            while True:
                print("\n==========💫UPDATE IN MENU💫============")
                print("1 : item_id")
                print("2 : item_name")
                print("3 : half price")
                print("4 : full price")
                print("5 : category")
                print("6 : add_time")
                print("7 : exit")

                ch = input("enter choice : ")

                if not ch.isdigit():
                    print("invalid choice! please enter number")
                    continue

                choice = int(ch)

                if choice >= 1 and choice <= 6:

                    print("\n1 : fast_food")
                    print("2 : non_veg_dishes")
                    print("3 : veg_dishes")
                    print("4 : roti_paratha")
                    print("5 : deserts")
                    print("6 : drinks")
                    print("7 : Exit")

                    cat = input("enter category : ")

                    if cat == "1":
                        category = "fast_food"
                    elif cat == "2":
                        category = "non_veg_dishes"
                    elif cat == "3":
                        category = "veg_dishes"
                    elif cat == "4":
                        category = "roti_paratha"
                    elif cat == "5":
                        category = "deserts"
                    elif cat == "6":
                        category = "drinks"
                    elif cat == "7":
                        print("=====exit=====")
                        break
                    else:
                        print("invalid category")
                        continue

                    found = False
                    updated = False
                    item = None

                    while True:
                        name = input("enter item name : ").strip()

                        for i in data[category]:

                            if i["item_name"].lower() == name.lower():

                                found = True
                                item = i

                                print("\n======= ITEM DETAILS =======")
                                print("S.No:", i["s.no"])
                                print("Item ID:", i["item_id"])
                                print("Item Name:", i["item_name"])
                                print("Half Price:", i["item_half_price"])
                                print("Full Price:", i["item_full_price"])
                                print("Category:", i["category"])
                                print("Add Time:", i["add_time"])

                                if choice == 1:

                                    while True:
                                        num1 = input("enter current item_id : ")

                                        if num1.isdigit() and int(i["item_id"]) == int(num1):

                                            num2 = input("enter new item_id : ")

                                            if num2.isdigit() and int(num2) > 0:

                                                duplicate = False

                                                for cat1 in data:
                                                    for j in data[cat1]:
                                                        if int(j["item_id"]) == int(num2)and j!=i:
                                                            duplicate = True
                                                            break
                                                    if duplicate:
                                                        break

                                                if not duplicate:
                                                    i["item_id"] = int(num2)
                                                    updated = True
                                                    print("update item_id successfully")
                                                    break
                                                else:
                                                    print("item_id already exists")

                                            else:
                                                print("please enter valid item_id")

                                        else:
                                            print("wrong current item_id! please enter again")

                                elif choice == 2:

                                    while True:
                                        num1 = input("enter current item_name : ")

                                        if i["item_name"].lower() == num1.lower():

                                            num2 = input("enter new item_name : ").strip()

                                            if len(num2) >= 3 and any(c.isalpha() for c in num2):


                                                duplicate = False

                                                for cat1 in data:
                                                    for j in data[cat1]:
                                                        if j["item_name"].lower() == num2.lower() and j != i:
                                                            duplicate = True
                                                            break
                                                    if duplicate:
                                                        break

                                                if not duplicate:
                                                    i["item_name"] = num2
                                                    updated = True
                                                    print("update item_name successfully")
                                                    break
                                                else:
                                                    print("item name already exists")

                                            else:
                                                print("please enter valid item name")

                                        else:
                                            print("wrong current item_name! please enter again")

                                elif choice == 3:

                                    while True:
                                        num1 = input("enter current half price : ")

                                        if num1.isdigit() and int(i["item_half_price"]) == int(num1):

                                            num2 = input("enter new half price : ")

                                            if num2.isdigit() and 0 < int(num2) <= int(i["item_full_price"]):
                                                i["item_half_price"] = int(num2)
                                                updated = True
                                                print("update half price successfully")
                                                break
                                            else:
                                                print("half price cannot be greater than full price")

                                        else:
                                            print("wrong current half price! please enter again")

                                elif choice == 4:

                                    while True:
                                        num1 = input("enter current full price : ")

                                        if num1.isdigit() and int(i["item_full_price"]) == int(num1):

                                            num2 = input("enter new full price : ")

                                            if num2.isdigit() and int(num2) >= int(i["item_half_price"]) and int(num2) > 0:
                                                i["item_full_price"] = int(num2)
                                                updated = True
                                                print("update full price successfully")
                                                break
                                            else:
                                                print("full price cannot be less than half price")

                                        else:
                                            print("wrong current full price! please enter again")

                                elif choice == 5:

                                    while True:
                                        num1 = input("enter current category : ")

                                        if i["category"].lower() == num1.lower():

                                            print("\n1 : fast_food")
                                            print("2 : non_veg_dishes")
                                            print("3 : veg_dishes")
                                            print("4 : roti_paratha")
                                            print("5 : deserts")
                                            print("6 : drinks")

                                            num2 = input("enter new category number : ")

                                            if num2 == "1":
                                                new_category = "fast_food"
                                            elif num2 == "2":
                                                new_category = "non_veg_dishes"
                                            elif num2 == "3":
                                                new_category = "veg_dishes"
                                            elif num2 == "4":
                                                new_category = "roti_paratha"
                                            elif num2 == "5":
                                                new_category = "deserts"
                                            elif num2 == "6":
                                                new_category = "drinks"
                                            else:
                                                print("please enter valid category")
                                                continue

                                            if new_category != category:

                                                data[category].remove(i)
                                                i["category"] = new_category
                                                data[new_category].append(i)

                                                updated = True
                                                print("update category successfully")

                                            else:
                                                print("same category! please select another category")

                                            break

                                        else:
                                            print("wrong current category! please enter again")

                                elif choice == 6:

                                    while True:
                                        num1 = input("enter current add_time : ")

                                        if i["add_time"] == num1:

                                            num2 = input("enter new add_time (DD-MM-YYYY HH:MM:SS AM/PM) : ")

                                            try:
                                                datetime.datetime.strptime(num2, "%d-%m-%Y %I:%M:%S %p")

                                                i["add_time"] = num2
                                                updated = True
                                                print("update add_time successfully")
                                                break

                                            except ValueError:
                                                print("please enter valid date and time")

                                        else:
                                            print("wrong current add_time! please enter again")

                                break

                        if found:
                            break

                        print("item not found! please enter item name again")

                    if updated:

                        item["update_time"] = datetime.datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")

                        with open(path1, "w") as file:
                            json.dump(data, file, indent=4)

                        print("\n======= UPDATED ITEM DETAILS =======")
                        print("S.No:", item["s.no"])
                        print("Item ID:", item["item_id"])
                        print("Item Name:", item["item_name"])
                        print("Half Price:", item["item_half_price"])
                        print("Full Price:", item["item_full_price"])
                        print("Category:", item["category"])
                        print("Add Time:", item["add_time"])
                        print("Update Time:", item["update_time"])

                elif choice == 7:
                    print("---exit---")
                    break

                else:
                    print("invalid choice")
                    continue
        except Exception as e:
            print("something went wrong : ", e)
        try:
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
                        print("back to menu")
                        return

                    else:
                        print("invalid choice")

        except Exception as e:
            print("error : ", e)


# ob = Update_menu()
# ob.update_menu()