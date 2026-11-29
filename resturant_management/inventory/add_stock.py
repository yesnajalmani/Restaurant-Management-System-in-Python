import json
import datetime
import os
import uuid

path = r"C:\Users\hp\OneDrive\Pictures\Desktop\project python\resturant_management\json\inventory.json"
path1 = os.path.join(path)


class Add_stock:
    def add_stock(self, email):
        while True:
            try:
                if os.path.exists(path1):
                    with open(path1, "r") as file:
                        data = json.load(file)
                else:
                    data = []
            except Exception as e:
                print("Something went wrong:", e)
                return
            try:
                print("=========== ADD RESTAURANT STOCK ===========")
                print("Login Email:", email)
                while True:
                    item_name = input("Enter stock item name: ").strip()
                    if len(item_name) >= 2 and item_name.replace(" ", "").isalpha():
                        found = False
                        for i in data:
                            if i["item_name"].lower() == item_name.lower():
                                found = True
                                break
                        if found:
                            print("Stock item already exists!")
                            continue
                        break
                    else:
                        print("Invalid stock item name")
                while True:
                    quantity = input("Enter stock quantity: ")
                    try:
                        quantity = float(quantity)
                        if quantity > 0:
                            break
                        else:
                            print("Quantity must be greater than zero")
                    except ValueError:
                        print("Invalid quantity")
                while True:
                    print("\n1 : Kg")
                    print("2 : Gram")
                    print("3 : Litre")
                    print("4 : Ml")
                    print("5 : Piece")
                    unit = input("Enter stock unit: ")
                    if unit == "1":
                        stock_unit = "Kg"
                        break
                    elif unit == "2":
                        stock_unit = "Gram"
                        break
                    elif unit == "3":
                        stock_unit = "Litre"
                        break
                    elif unit == "4":
                        stock_unit = "Ml"
                        break
                    elif unit == "5":
                        stock_unit = "Piece"
                        break
                    else:
                        print("Invalid choice")
                while True:
                    try:
                        price = float(input("Enter price per unit: "))
                        if price > 0:
                            break
                        else:
                            print("Price must be greater than zero")
                    except ValueError:
                        print("Invalid price")

                total_price = round(quantity * price, 2)

                while True:

                    item_id = int(uuid.uuid4().hex[:4], 16)

                    found = False

                    for i in data:

                        if int(i["item_id"]) == item_id:
                            found = True
                            break

                    if not found:
                        break
                sr_no = len(data) + 1

                add_time = datetime.datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")
                role="admin"

                stock = {
                    "sr_no": sr_no,
                    "item_id": item_id,
                    "item_name": item_name,
                    "quantity": quantity,
                    "unit": stock_unit,
                    "price": price,
                    "total_price": total_price,
                    "added_by": role,
                    "add_time": add_time
                }

                data.append(stock)

                try:

                    with open(path1, "w") as file:
                        json.dump(data, file, indent=4)

                except Exception as e:

                    print("Something went wrong:", e)
                    return


                print("\n========== STOCK DETAILS ==========")

                print("Sr. No:", sr_no)
                print("Item ID:", item_id)
                print("Stock Name:", item_name)
                print("Quantity:", quantity, stock_unit)
                print("Price Per Unit:", price)
                print("Total Price:", total_price)
                print("Added By:", role)
                print("Add Time:", add_time)

                print("\nStock added successfully!")
            except Exception as e:
                print("something wents wrong : ",e)
            try:
                while True:

                    print("\n1 : Add another stock")
                    print("2 : Back to menu")

                    choice = input("Enter choice: ")

                    if choice == "1":
                        break

                    elif choice == "2":
                        return

                    else:
                        print("Invalid choice!")
            except Exception as e:
                print("error : ",e)

# ob = Add_stock()
# ob.add_stock("afreen@gmail.com")