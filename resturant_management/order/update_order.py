
import json
import datetime
import os

path = r"C:\Users\hp\OneDrive\Pictures\Desktop\project python\resturant_management\json\orders.json"
path1 = os.path.join(path)

menu_path = r"C:\Users\hp\OneDrive\Pictures\Desktop\project python\resturant_management\json\menu.json"


class Update_order:

    def update_order(self):
        while True:

            try:
                with open(path1, "r") as file:
                    data = json.load(file)

            except Exception as e:
                print("Something went wrong:", e)
                return
            try:

                while True:
                    order_id = input("enter order id for verification : ")
                    
                    if not order_id.isdigit():
                        print("invalid order id")
                        continue

                    found = False

                    for i in data:

                        if int(i["order_id"]) == int(order_id):
                            found = True
                            break

                    if found:
                        break
                    print("order id verification failed!")
                while True:
                    print("\n=================UPDATE MENU================")
                    print("1 : customer name")
                    print("2 : order status")
                    print("3 : food item name")
                    print("4 : quantity")
                    print("5 : remove food item")
                    print("6 : exit")

                    ch = input("enter choice : ")

                    if not ch.isdigit():
                        print("invalid choice! please enter number")
                        continue

                    choice = int(ch)

                    if choice == 6:
                        print("---exit--")
                        break

                    if choice not in [1, 2, 3, 4, 5]:
                        print("invalid choice")
                        continue
                    if choice == 1:
                        while True:
                            name1 = input("enter current customer name : ").strip()
                            if i["customer_name"].lower() == name1.lower():
                                break   
                            print("customer name not found! please enter again")
                        while True:   
                            name2 = input("enter new customer name : ").strip()

                            if len(name2) >= 3 and name2.replace(" ", "").isalpha():

                                i["customer_name"] = name2
                                print("save customer name successfully")
                                break

                            else:
                                print("invalid customer name")
                

                    elif choice == 2:
                        while True:

                            print("Current Status:", i["status"])

                            status1 = input("enter current order status : ").strip()

                            if i["status"].lower() == status1.lower():
                                break

                            print("current status not found! please enter again")

                        print("1 : Pending")
                        print("2 : Preparing")
                        print("3 : Completed")
                        while True:
                            status = input("enter new status : ")

                            if status == "1":
                                i["status"] = "Pending"
                                break

                            elif status == "2":
                                i["status"] = "Preparing"
                                break

                            elif status == "3":
                                i["status"] = "Completed"
                                break

                            else:
                                print("invalid status! please enter again")
                                

                        print("save order status successfully")

                    elif choice == 3:
                        try:

                            with open(menu_path, "r") as file:
                                menu_data = json.load(file)

                        except Exception as e:
                            print("Menu file error:", e)
                            continue
                        while True:
                            item1 = input("enter current food item name : ").strip()
                            item_found = False

                            for j in i["order_items"]:

                                if j["item_name"].lower() == item1.lower():
                                    item_found = True
                                    break

                            if item_found:
                                break

                            print("food item not found! please enter again")

                        while True:
                            item2 = input("enter new food item name : ").strip()

                            found_item = None

                            for category in menu_data:

                                for k in menu_data[category]:

                                    if k["item_name"].lower() == item2.lower():
                                        found_item = k
                                        break

                                if found_item:
                                    break

                            if found_item:
                                break

                            print("new food item not found in menu! please enter again")

                        j["item_id"] = found_item["item_id"]
                        j["item_name"] = found_item["item_name"]

                        if j["food_size"] == "Half":
                            j["price"] = found_item["item_half_price"]

                        else:
                            j["price"] = found_item["item_full_price"]

                        j["item_total"] = j["price"] * j["quantity"]

                        i["total_amount"] = sum(item["item_total"] for item in i["order_items"])

                        print("save food item successfully")
                        print("new total amount:", i["total_amount"])
                    elif choice == 4:
                        while True:
                            item_name = input("enter food item name : ").strip()

                            item_found = False

                            for j in i["order_items"]:

                                if j["item_name"].lower() == item_name.lower():
                                    item_found = True
                                    break

                            if item_found:
                                break

                            print("food item not found! please enter again")

                        try:
                            while True:
                                quantity1 = input("enter current quantity : ").strip()
                                if not quantity1.isdigit() or int(quantity1) <= 0:
                                    print("invalid quantity")
                                    continue
                                quantity1 = int(quantity1)

                                if j["quantity"] == quantity1:
                                    break

                                print("quantity not found! please enter again")

                            while True:
                                quantity2 = input("enter new quantity : ").strip()
                                if not quantity2.isdigit() or int(quantity2) <= 0:
                                    print("quantity must be greater than zero")
                                    continue
                                quantity2 = int(quantity2)
                                break


                            j["quantity"] = quantity2

                            j["item_total"] = j["price"] * j["quantity"]

                            i["total_amount"] = sum(item["item_total"]for item in i["order_items"])

                            print("save quantity successfully")
                            print("new total amount:", i["total_amount"])

                        except Exception as e:
                            print("quantity error:", e)
                            continue
                    elif choice == 5:

                        if len(i["order_items"]) <= 1:
                            print("Order must contain at least one food item!")
                            continue
                        while True:
                            item_name = input("enter food item name : ").strip()

                            item_found = False

                            for j in i["order_items"]:

                                if j["item_name"].lower() == item_name.lower():
                                    item_found = True
                                    break

                            if item_found:
                                break

                            print("food item not found! please enter again")


                            i["order_items"].remove(j)

                            i["total_amount"] = sum(item["item_total"]
                                for item in i["order_items"])

                            print("food item removed successfully")
                            print("new total amount:", i["total_amount"])

                    if choice in [1, 2, 3, 4, 5 ]:

                        with open(path1, "w") as file:
                            json.dump(data, file, indent=4)

                        update_time = datetime.datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")

                        print("Update Time:", update_time)
            except Exception as e:
                print("something wents wrong : ",e) 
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
                        return

                    else:
                        print("invalid choice")
            except Exception as e:
                print("error : ",e)


# ob = Update_order()
# ob.update_order()