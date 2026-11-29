
import json
import datetime
import os
import math
import copy

path = r"C:\Users\hp\OneDrive\Pictures\Desktop\project python\resturant_management\json\bills.json"
path1 = os.path.join(path)

menu_path = r"C:\Users\hp\OneDrive\Pictures\Desktop\project python\resturant_management\json\menu.json"


class Update_bill:

    def update_bill(self):

        while True:

            try:

                with open(path1, "r") as file:
                    data = json.load(file)

            except Exception as e:
                print("Something went wrong:", e)
                return

            print("\n========== UPDATE BILL ==========")
            print("1 : Customer name")
            print("2 : Table number")
            print("3 : Food item name")
            print("4 : Quantity")
            print("5 : Price")
            print("6 : Exit")

            ch = input("Enter choice : ")

            if not ch.isdigit():
                print("Invalid choice! Please enter number")
                continue

            choice = int(ch)

            if choice == 6:

                while True:

                    print("\n1 : Update again")
                    print("2 : Back to menu")

                    ch = input("Enter choice : ")

                    if ch == "1":
                        break

                    elif ch == "2":
                        return

                    else:
                        print("Invalid choice")

                continue

            if choice < 1 or choice > 6:
                print("Invalid choice")
                continue

            # Bill ID Verification

            bill_id = input("Enter bill ID for verification : ").strip()

            found = False

            for i in data:

                if i["bill_id"].lower() == bill_id.lower():

                    found = True
                    break

            if not found:
                print("Bill ID verification failed!")
                continue

            # Original Bill Backup

            old_bill = copy.deepcopy(i)

            # Customer Name

            if choice == 1:

                name1 = input("Enter current customer name : ").strip()
                name2 = input("Enter new customer name : ").strip()

                if i["customer_name"] == name1:

                    if len(name2) >= 3 and name2.replace(" ", "").isalpha():

                        i["customer_name"] = name2
                        print("Save customer name successfully")

                    else:
                        print("Invalid customer name")
                        continue

                else:
                    print("Customer name not found")
                    continue

            # Table Number

            elif choice == 2:

                table1 = input("Enter current table number : ")
                table2 = input("Enter new table number : ")

                if not table1.isdigit() or not table2.isdigit():
                    print("Invalid table number")
                    continue

                if int(i["table_number"]) == int(table1):

                    if int(table2) > 0:

                        i["table_number"] = int(table2)
                        print("Save table number successfully")

                    else:
                        print("Invalid table number")
                        continue

                else:
                    print("Table number not found")
                    continue

            # Food Item Name

            elif choice == 3:

                item1 = input("Enter current food item name : ").strip()
                item2 = input("Enter new food item name : ").strip()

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
                    print("Save food item successfully")

                else:
                    print("Food item not found")
                    continue

            # Quantity

            elif choice == 4:

                item_name = input("Enter food item name : ").strip()

                item_found = False

                for j in i["order_items"]:

                    if j["item_name"].lower() == item_name.lower():

                        try:

                            quantity1 = int(
                                input("Enter current quantity : ")
                            )

                            quantity2 = int(
                                input("Enter new quantity : ")
                            )

                            if quantity2 <= 0:
                                print("Quantity must be greater than zero")
                                break

                            if j["quantity"] == quantity1:

                                j["quantity"] = quantity2

                                j["item_total"] = (
                                    j["price"] * quantity2
                                )

                                item_found = True

                                print("Save quantity successfully")

                            else:
                                print("Quantity not found")

                        except ValueError:
                            print("Invalid quantity")

                        break

                if not item_found:
                    print("Food item not found or quantity not updated")
                    continue

            # Price

            elif choice == 5:

                item_name = input("Enter food item name : ").strip()

                item_found = False

                for j in i["order_items"]:

                    if j["item_name"].lower() == item_name.lower():

                        try:

                            price1 = float(
                                input("Enter current price : ")
                            )

                            price2 = float(
                                input("Enter new price : ")
                            )

                            if not math.isfinite(price1) or not math.isfinite(price2):
                                print("Invalid price")
                                break

                            if price2 <= 0:
                                print("Price must be greater than zero")
                                break

                            if float(j["price"]) == price1:

                                j["price"] = price2

                                j["item_total"] = (
                                    j["price"] * j["quantity"]
                                )

                                item_found = True

                                print("Save price successfully")

                            else:
                                print("Price not found")

                        except ValueError:
                            print("Invalid price")

                        break

                if not item_found:
                    print("Food item not found or price not updated")
                    continue

            # Calculate Updated Bill

            subtotal = sum(
                item["item_total"]
                for item in i["order_items"]
            )

            discount = float(i["discount"])

            if discount > subtotal:

                data[data.index(i)] = old_bill

                print("Discount cannot be greater than new subtotal")
                print("Bill update cancelled")
                continue

            i["subtotal"] = round(subtotal, 2)

            i["gst"] = round(subtotal * 5 / 100, 2)

            i["total_amount"] = round(
                i["subtotal"] + i["gst"] - discount, 2
            )

            # Save Updated Data

            try:

                with open(path1, "w") as file:
                    json.dump(data, file, indent=4)

            except Exception as e:

                print("Something went wrong:", e)
                continue

            # Display Updated Bill

            print("\n========== UPDATED BILL ==========")

            print("Bill ID :", i["bill_id"])
            print("Order ID :", i["order_id"])
            print("Customer Name :", i["customer_name"])
            print("Table Number :", i["table_number"])

            print("\n---------- FOOD ITEMS ----------")

            for item in i["order_items"]:

                print("--------------------------------")
                print("Item Name :", item["item_name"])
                print("Food Size :", item["food_size"])
                print("Price :", item["price"])
                print("Quantity :", item["quantity"])
                print("Item Total :", item["item_total"])

            print("--------------------------------")
            print("Subtotal :", i["subtotal"])
            print("GST (5%) :", i["gst"])
            print("Discount :", i["discount"])
            print("Grand Total :", i["total_amount"])

            update_time = datetime.datetime.now().strftime(
                "%d-%m-%Y %I:%M:%S %p"
            )

            print("Update Time:", update_time)

            print("\nBill updated successfully!")


# ob = Update_bill()
# ob.update_bill()