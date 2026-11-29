
import json
import datetime
import os

path = r"C:\Users\hp\OneDrive\Pictures\Desktop\project python\resturant_management\json\orders.json"
path1 = os.path.join(path)

menu_path = r"C:\Users\hp\OneDrive\Pictures\Desktop\project python\resturant_management\json\menu.json"
table_path = r"C:\Users\hp\OneDrive\Pictures\Desktop\project python\resturant_management\json\table_booking.json"


class Update_order:

    def update_order(self):

        try:
            with open(path1, "r") as file:
                data = json.load(file)

        except Exception as e:
            print("Something went wrong:", e)
            return
        try:

            while True:

                print("=================UPDATE MENU================")
                print("1 : customer name")
                print("2 : table number")
                print("3 : order status")
                print("4 : food item name")
                print("5 : quantity")
                print("6 : remove food item")
                print("7 : exit")

                ch = input("enter choice : ")

                if not ch.isdigit():
                    print("invalid choice! please enter number")
                    continue

                choice = int(ch)

                if choice == 7:
                    print("---exit--")
                    break

                if choice not in [1, 2, 3, 4, 5, 6]:
                    print("invalid choice")
                    continue

                order_id = input("enter order id for verification : ")

                if not order_id.isdigit():
                    print("invalid order id")
                    continue

                found = False

                for i in data:

                    if int(i["order_id"]) == int(order_id):
                        found = True
                        break

                if not found:
                    print("order id verification failed!")
                    continue

                # Customer Name

                if choice == 1:

                    name1 = input("enter current customer name : ").strip()
                    name2 = input("enter new customer name : ").strip()

                    if i["customer_name"] == name1:

                        if len(name2) >= 3 and name2.replace(" ", "").isalpha():

                            i["customer_name"] = name2
                            print("save customer name successfully")

                        else:
                            print("invalid customer name")

                    else:
                        print("customer name not found")

                # Table Number

                elif choice == 2:

                    try:

                        table1 = int(input("enter current table number : "))
                        table2 = int(input("enter new table number : "))

                        if i["table_number"] == table1:

                            if table2 <= 0:
                                print("invalid table number")
                                continue

                            # Check table booking

                            today = datetime.date.today().strftime("%d-%m-%Y")

                            with open(table_path, "r") as file:
                                table_data = json.load(file)

                            table_found = False

                            for category in table_data:

                                for t in table_data[category]:

                                    if (
                                        t["table_number"] == table2
                                        and t["booking_date"] == today
                                        and t["booking_status"] == "confirmed"
                                    ):
                                        table_found = True
                                        break

                                if table_found:
                                    break

                            if table_found:

                                i["table_number"] = table2
                                print("save table number successfully")

                            else:
                                print("No confirmed booking found for this table today!")

                        else:
                            print("table number not found")

                    except ValueError:
                        print("invalid table number")

                    except Exception as e:
                        print("Something went wrong:", e)

                # Order Status

                elif choice == 3:

                    print("1 : Pending")
                    print("2 : Preparing")
                    print("3 : Completed")

                    status = input("enter new status : ")

                    if status == "1":
                        i["status"] = "Pending"

                    elif status == "2":
                        i["status"] = "Preparing"

                    elif status == "3":
                        i["status"] = "Completed"

                    else:
                        print("invalid status")
                        continue

                    print("save order status successfully")

                # Food Item Name

                elif choice == 4:

                    item1 = input("enter current food item name : ").strip()
                    item2 = input("enter new food item name : ").strip()

                    try:

                        with open(menu_path, "r") as file:
                            menu_data = json.load(file)

                    except Exception as e:
                        print("Menu file error:", e)
                        continue

                    found_item = None

                    for category in menu_data:

                        for j in menu_data[category]:

                            if j["item_name"].lower() == item2.lower():
                                found_item = j
                                break

                        if found_item:
                            break

                    if found_item is None:
                        print("New food item not found in menu!")
                        continue

                    item_found = False

                    for j in i["order_items"]:

                        if j["item_name"].lower() == item1.lower():

                            j["item_id"] = found_item["item_id"]
                            j["item_name"] = found_item["item_name"]

                            if j["food_size"] == "Half":
                                j["price"] = found_item["item_half_price"]

                            else:
                                j["price"] = found_item["item_full_price"]

                            j["item_total"] = j["price"] * j["quantity"]

                            item_found = True
                            break

                    if item_found:

                        i["total_amount"] = sum(
                            item["item_total"]
                            for item in i["order_items"]
                        )

                        print("save food item successfully")
                        print("new total amount:", i["total_amount"])

                    else:
                        print("food item not found")

                # Quantity

                elif choice == 5:

                    item_name = input("enter food item name : ").strip()

                    item_found = False

                    for j in i["order_items"]:

                        if j["item_name"].lower() == item_name.lower():

                            try:

                                quantity1 = int(input("enter current quantity : "))
                                quantity2 = int(input("enter new quantity : "))

                                if quantity2 <= 0:
                                    print("quantity must be greater than zero")
                                    break

                                if j["quantity"] == quantity1:

                                    j["quantity"] = quantity2

                                    j["item_total"] = j["price"] * quantity2

                                    i["total_amount"] = sum(
                                        item["item_total"]
                                        for item in i["order_items"]
                                    )

                                    print("save quantity successfully")
                                    print("new total amount:", i["total_amount"])

                                else:
                                    print("quantity not found")

                            except ValueError:
                                print("invalid quantity")

                            item_found = True
                            break

                    if not item_found:
                        print("food item not found")

                # Remove Food Item

                elif choice == 6:

                    if len(i["order_items"]) <= 1:
                        print("Order must contain at least one food item!")
                        continue

                    item_name = input("enter food item name : ").strip()

                    item_found = False

                    for j in i["order_items"]:

                        if j["item_name"].lower() == item_name.lower():

                            i["order_items"].remove(j)

                            i["total_amount"] = sum(
                                item["item_total"]
                                for item in i["order_items"]
                            )

                            print("food item removed successfully")
                            print("new total amount:", i["total_amount"])

                            item_found = True
                            break

                    if not item_found:
                        print("food item not found")

                # Save Updated Data

                if choice in [1, 2, 3, 4, 5, 6]:

                    with open(path1, "w") as file:
                        json.dump(data, file, indent=4)

                    update_time = datetime.datetime.now().strftime(
                        "%d-%m-%Y %I:%M:%S %p"
                    )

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