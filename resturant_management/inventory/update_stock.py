import json
import datetime
import os

path = r"C:\Users\hp\OneDrive\Pictures\Desktop\project python\resturant_management\json\inventory.json"
path1 = os.path.join(path)


class Update_stock:

    def update_stock(self):

        while True:

            try:

                with open(path1, "r") as file:
                    data = json.load(file)

            except Exception as e:
                print("Something went wrong:", e)
                return
            try:

                if not data:
                    print("No stock available!")
                    return

                print("\n========== UPDATE STOCK ==========")
                print("1 : Stock Name")
                print("2 : Quantity")
                print("3 : Price")
                print("4 : Add More Stock")
                print("5 : Exit")

                ch = input("Enter choice : ")

                if not ch.isdigit():
                    print("Invalid choice! Please enter number")
                    continue

                choice = int(ch)

                if choice == 5:
                    print("--- Exit ---")
                    break

                if choice < 1 or choice > 5:
                    print("Invalid choice")
                    continue

                # Stock ID Verification

                item_id = input("Enter stock item ID : ")

                if not item_id.isdigit():
                    print("Invalid item ID")
                    continue

                found = False

                for i in data:

                    if int(i["item_id"]) == int(item_id):
                        found = True
                        break

                if not found:
                    print("Stock item ID verification failed!")
                    continue

                # Stock Name

                if choice == 1:

                    name1 = input("Enter current stock name : ").strip()
                    name2 = input("Enter new stock name : ").strip()

                    if i["item_name"].lower() == name1.lower():

                        if len(name2) < 2 or not name2.replace(" ", "").isalpha():
                            print("Invalid stock name")
                            continue

                        duplicate = False

                        for j in data:

                            if (
                                j["item_name"].lower() == name2.lower()
                                and j["item_id"] != i["item_id"]
                            ):
                                duplicate = True
                                break

                        if duplicate:
                            print("Stock item already exists!")
                            continue

                        i["item_name"] = name2

                        print("Stock name updated successfully")

                    else:
                        print("Stock name not found")
                        continue

                # Quantity

                elif choice == 2:

                    try:

                        quantity1 = float(
                            input("Enter current quantity : ")
                        )

                        quantity2 = float(
                            input("Enter new quantity : ")
                        )

                        if quantity2 <= 0:
                            print("Quantity must be greater than zero")
                            continue

                        if i["quantity"] == quantity1:

                            i["quantity"] = quantity2

                            i["total_price"] = round(
                                quantity2 * i["price"], 2
                            )

                            print("Stock quantity updated successfully")

                        else:
                            print("Current quantity not matched")
                            continue

                    except ValueError:
                        print("Invalid quantity")
                        continue

                # Price

                elif choice == 3:

                    try:

                        price1 = float(
                            input("Enter current price : ")
                        )

                        price2 = float(
                            input("Enter new price : ")
                        )

                        if price2 <= 0:
                            print("Price must be greater than zero")
                            continue

                        if i["price"] == price1:

                            i["price"] = price2

                            i["total_price"] = round(
                                i["quantity"] * price2, 2
                            )

                            print("Stock price updated successfully")

                        else:
                            print("Current price not matched")
                            continue

                    except ValueError:
                        print("Invalid price")
                        continue

                # Add More Stock

                elif choice == 4:

                    try:

                        extra_quantity = float(
                            input("Enter additional stock quantity : ")
                        )

                        if extra_quantity <= 0:
                            print("Quantity must be greater than zero")
                            continue

                        i["quantity"] += extra_quantity

                        i["total_price"] = round(
                            i["quantity"] * i["price"], 2
                        )

                        print("Stock added successfully")

                    except ValueError:
                        print("Invalid quantity")
                        continue

                # Save Updated Data

                try:

                    with open(path1, "w") as file:
                        json.dump(data, file, indent=4)

                except Exception as e:
                    print("Something went wrong:", e)
                    return

                # Updated Stock Details

                print("\n========== UPDATED STOCK DETAILS ==========")

                print("Sr. No:", i["sr_no"])
                print("Item ID:", i["item_id"])
                print("Stock Name:", i["item_name"])
                print("Quantity:", i["quantity"], i["unit"])
                print("Price Per Unit:", i["price"])
                print("Total Price:", i["total_price"])

                update_time = datetime.datetime.now().strftime(
                    "%d-%m-%Y %I:%M:%S %p"
                )

                print("Update Time:", update_time)

                print("\nStock updated successfully!")
            except Exception as e:
                print("something wents wrong : ",e)
            try:
                while True:

                    print("\n1 : Update again")
                    print("2 : Back to menu")

                    ch = input("Enter choice : ")

                    if not ch.isdigit():
                        print("Invalid choice! Please enter number")
                        continue

                    choice = int(ch)

                    if choice == 1:
                        self.update_stock()
                        break

                    elif choice == 2:
                        break

                    else:
                        print("Invalid choice")
            except Exception as e :
                print("error : ",e)


# ob = Update_stock()
# ob.update_stock()