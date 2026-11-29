from resturant_management.order.add_order import Add_order
import json
import datetime
import os
import uuid
path = r"C:\Users\hp\OneDrive\Pictures\Desktop\project python\resturant_management\json\table_booking.json"



if os.path.exists(path):

    try:
        with open(path, "r") as file:
            data = json.load(file)

        if isinstance(data, list):
            data = {
                "2_seater": [],
                "4_seater": [],
                "6_seater": [],
                "large_table": [],
                "waiting_list": []
            }
        else:
            data.setdefault("2_seater", [])
            data.setdefault("4_seater", [])
            data.setdefault("6_seater", [])
            data.setdefault("large_table", [])
            data.setdefault("waiting_list", [])

    except Exception as e:
        print("Table file error:", e)
        data = {
            "2_seater": [],
            "4_seater": [],
            "6_seater": [],
            "large_table": [],
            "waiting_list": []
        }

else:
    data = {
        "2_seater": [],
        "4_seater": [],
        "6_seater": [],
        "large_table": [],
        "waiting_list": []
    }


class Table_booking:

    def table_booking(self, email,today_only=False):
        try:
            if len(data) >= 5:
                print("admin already registered, only one admin allowed")
                return


            print("===========: table booking :===========")
            while True:

                print("===============choose  table================")
                print("1. 2_seater")
                print("2. 4_seater")
                print("3. 6_seater")
                print("4. large_table")
                print("5. Exit")

                choice = input("Enter table choice: ")

                if choice == "1":
                    category = "2_seater"

                elif choice == "2":
                    category = "4_seater"

                elif choice == "3":
                    category = "6_seater"

                elif choice == "4":
                    category = "large_table"

                elif choice == "5" and not today_only:
                    print("----======exit=======----")
                    return None

                else:
                    print("Invalid choice!")
                    continue

                while True:

                    members = input("enter number of members : ")

                    if members.isdigit() and int(members) > 0:
                        members = int(members)
                        if category == "2_seater" and members > 2:
                            print("this table is only for 2 members")

                        elif category == "4_seater" and members > 4:
                            print("this table is only for 4 members")

                        elif category == "6_seater" and members > 6:
                            print("this table is only for 6 members")

                        elif category == "large_table" and members <= 6:
                            print("please select small table according to members")

                        else:
                            break
                    else:
                        with open("resturant_management/log/error.log", "a") as file:
                            file.write(f"[{datetime.datetime.now()}] [ERROR] - invalid members - {members}\n")

                        print("invalid members")
                if today_only:

                    booking_date_obj = datetime.date.today()
                    booking_date = booking_date_obj.strftime("%d-%m-%Y")

                    print("booking date :", booking_date)

                else:
                    while True:

                        booking_date = input("enter booking date (DD-MM-YYYY) : ")

                        try:
                            booking_date_obj = datetime.datetime.strptime(booking_date, "%d-%m-%Y").date()

                            if booking_date_obj < datetime.date.today():
                                print("past date booking not allowed")
                                continue
                            booking_date = booking_date_obj.strftime("%d-%m-%Y")
                            break

                        except ValueError:
                            print("invalid booking date")

                while True:

                    booking_time = input("enter booking time : ")

                    try:
                        booking_time_obj = datetime.datetime.strptime(booking_time, "%I:%M %p")
                        booking_time = booking_time_obj.strftime("%I:%M %p")
                        break

                    except ValueError:
                        print("invalid booking time")

                

                available_table = None

                for table_no in range(1, 6):

                    booked = False

                    for booking in data[category]:

                        if (booking.get("table_number") == table_no
                            and booking.get("booking_date") == booking_date
                            and booking.get("booking_time") == booking_time
                            and booking.get("booking_status") == "confirmed"):

                            booked = True
                            break

                    if not booked:
                        available_table = table_no
                        break

                if available_table is not None:

                    booking_status = "confirmed"
                    table_number = available_table

                else:

                    booking_status = "waiting"
                    table_number = None

                self.uuid = int(uuid.uuid4().hex[:4], 16)

                while True:

                    found = False

                    for category_name in data:

                        for i in data[category_name]:

                            if int(i["booking_id"]) == self.uuid:
                                found = True
                                break

                        if found:
                            break

                    if not found:
                        break

                    self.uuid = int(uuid.uuid4().hex[:4], 16)

                if booking_status == "confirmed":
                    count = len(data[category]) + 1

                else:
                    count = len(data["waiting_list"]) + 1

                add_time = datetime.datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")

                table = {
                    "s.no": count,
                    "booking_id": self.uuid,
                    "table_number": table_number,
                    # "customer_email": email,
                    "table_category": category,
                    "members": members,
                    "booking_date": booking_date,
                    "booking_time": booking_time,
                    "booking_status": booking_status,
                    "add_time": add_time
                }
                if booking_status == "confirmed":
                    data[category].append(table)
                else:
                    data["waiting_list"].append(table)
                try:

                    with open(path, "w") as file:
                        json.dump(data, file, indent=4)

                except Exception as e:

                    print("Something went wrong:", e)

                    if booking_status == "confirmed":
                        data[category].remove(table)

                    else:
                        data["waiting_list"].remove(table)

                    return None

                if booking_status == "confirmed":

                    print("table booking successfully")
                    print("Table Number:", table_number)
                    print("Booking ID:", self.uuid)

                    if today_only:
                        return table
                    while True:

                        choice = input(
                            "Do you want to add order now? (yes/no): "
                        ).strip().lower()

                        if choice == "yes":

                            ob = Add_order()
                            ob.add_order(email)
                            break

                        elif choice == "no":
                            break

                        else:
                            print("invalid choice")
                
                else:

                    print("All tables are booked!")
                    print("Your booking is in waiting list.")
                    print("Booking ID:", self.uuid)

                    if today_only:
                        return table
                if today_only:
                    return table   
        
                while True:

                    print("\n1 : add another table ")
                    print("2 : back to menu")

                    choice = input("enter choice : ")

                    if choice == "1":
                        break

                    elif choice == "2":
                        return None

                    else:
                        print("invalid choice")

        except Exception as e:
            print("something wents wrong : ",e)
            return None
            


# ob = Table_booking()
# ob.table_booking("yesna@gmail.com")