import json
import datetime
import os
import uuid
from resturant_management.menu_card.show_menu import Show_menu

path = r"C:\Users\hp\OneDrive\Pictures\Desktop\project python\resturant_management\json\orders.json"
path1 = path
menu_path = r"C:\Users\hp\OneDrive\Pictures\Desktop\project python\resturant_management\json\menu.json"
table_path = r"C:\Users\hp\OneDrive\Pictures\Desktop\project python\resturant_management\json\table_booking.json"

class Add_order:
    def add_order(self, email):
        try:
            while True:
                try:
                    if os.path.exists(path1):
                        with open(path1, "r") as file:
                            data = json.load(file)
                    else:
                        data = []
                    with open(menu_path, "r") as file:
                        menu_data = json.load(file)
                    with open(table_path, "r") as file:
                        table_data = json.load(file)
                except Exception as e:
                    print("Something went wrong:", e)
                    return
                print("=========== TAKE CUSTOMER ORDER ===========")

                while True:
                    customer_name = input("Enter customer name: ").strip()
                    if len(customer_name) >= 3 and customer_name.replace(" ", "").isalpha():
                        break
                    else:
                        print("Invalid customer name")
                while True:
                    booking_id = input("Enter Booking ID: ").strip()

                    if not booking_id.isdigit():
                        print("Invalid Booking ID!")
                        continue

                    today = datetime.date.today().strftime("%d-%m-%Y")

                    booking_found = None

                    for category in ["2_seater", "4_seater", "6_seater", "large_table"]:

                        for i in table_data.get(category, []):

                            if (
                                str(i.get("booking_id", "")) == booking_id
                                and i.get("booking_status", "").lower() == "confirmed"
                                and i.get("booking_date") == today
                            ):
                                booking_found = i
                                break

                        if booking_found:
                            break

                    if booking_found:
                        print("\n========== BOOKING DETAILS ==========")

                        table_number = booking_found["table_number"]
                        table_category = booking_found["table_category"]
                        booking_time = booking_found["booking_time"]
                        
                        print("Booking ID:", booking_id)
                        print("Table Number:", table_number)
                        print("Table Category:", table_category)
                        print("Booking Time:", booking_time)
                        

                        print("\nBooking verified successfully!")
                        break

                    else:
                        print("Invalid Booking ID or booking not confirmed for today!")

                while True:

                    choice = input(
                        "Do you want to show food menu? (yes/no): "
                    ).strip().lower()

                    if choice == "yes":
                        ob = Show_menu()
                        ob.show_menu()
                        break

                    elif choice == "no":
                        break

                    else:
                        print("invalid choice")

                order_items = []
                total = 0
                while True:
                    item_name = input("Enter food item name: ").strip()
                    found_item = None
                    for category in menu_data:
                        for i in menu_data[category]:
                            if i["item_name"].lower() == item_name.lower():
                                found_item = i
                                break
                        if found_item:
                            break
                    if found_item is None:
                        print("Food item not found in menu!")
                        continue
                    print("\n========== FOOD DETAILS ==========")
                    print("Item Name:", found_item["item_name"])
                    print("Half Price:", found_item["item_half_price"])
                    print("Full Price:", found_item["item_full_price"])
                    while True:
                        print("\n1 : Half")
                        print("2 : Full")
                        size = input("Enter food size: ")
                        if size == "1":
                            food_size = "Half"
                            price = found_item["item_half_price"]
                            break
                        elif size == "2":
                            food_size = "Full"
                            price = found_item["item_full_price"]
                            break
                        else:
                            print("Invalid choice")
                    while True:
                        quantity = input("Enter quantity: ")
                        if quantity.isdigit() and int(quantity) > 0:
                            quantity = int(quantity)
                            break
                        else:
                            print("Invalid quantity")
                    item_total = price * quantity
                    total += item_total
                    order_items.append({
                        "item_id": found_item["item_id"],
                        "item_name": found_item["item_name"],
                        "food_size": food_size,
                        "price": price,
                        "quantity": quantity,
                        "item_total": item_total
                    })

                    print("Item added successfully!")

                    while True:
                        choice = input("Add another item? (yes/no): ").lower()
                        if choice == "yes":
                            break
                        elif choice == "no":
                            break
                        else:
                            print("Invalid choice")
                    if choice == "no":
                        break
                while True:
                    order_id = int(uuid.uuid4().hex[:4], 16)
                    found = False
                    for i in data:
                        if int(i["order_id"]) == order_id:
                            found = True
                            break
                    if not found:
                        break
                sr_no = len(data) + 1
                add_time = datetime.datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")
                order = {
                    "sr_no": sr_no,
                    "order_id": order_id,
                    "booking_id": booking_id,
                    "customer_name": customer_name,
                    "table_number": table_number,
                    "table_category": table_category,
                    "booking_time": booking_time,
                    "order_items": order_items,
                    "total_amount": total,
                    "order_time": add_time,
                    "status": "Pending",
                    

                }

                data.append(order)
        
                try:
                    with open(path1, "w") as file:
                        json.dump(data, file, indent=4)
                except Exception as e:
                    print("Something went wrong while saving order:", e)
                    data.remove(order)
                    return
                print("\n========== ORDER DETAILS ==========")

                print("Sr. No:", sr_no)
                print("Order ID:", order_id)
                # print("Staff Email:", email)
                print("Customer:", customer_name)
                print("Table Number:", table_number)

                for item in order_items:

                    print( item["item_name"],
                        item["food_size"],
                        "x", item["quantity"],
                        "=", item["item_total"]
                    )

                print("Total Bill:", total)
                print("Order Time:", add_time)
                print("Order saved successfully!")
            
                try:
                    while True:

                        print("\n1 : Add another order")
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
                    return
        except Exception as e :
                    print("something wents wrong : ",e)

# ob = Add_order()
# ob.add_order("afreen@gmail.com")