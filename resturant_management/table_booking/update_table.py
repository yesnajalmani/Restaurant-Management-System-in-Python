
import json
import datetime
import os
path = r"C:\Users\hp\OneDrive\Pictures\Desktop\project python\resturant_management\json\table_booking.json"
path1 = os.path.join(path)
class Update_table:
    def update_table(self):
       
        while True:
            try:
                with open(path1, "r") as file:
                    data = json.load(file)
            except Exception as e:
                print("Something went wrong:", e)
                return
            data.setdefault("waiting_list", [])
            try:

                while True:

                    booking_id = input("enter booking id for verification : ")

                    if not booking_id.isdigit():
                        print("invalid booking id")
                        continue

                    found = False

                    for category in data:

                        for i in data[category]:

                            if int(i["booking_id"]) == int(booking_id):
                                found = True
                                break

                        if found:
                            break

                    if found:
                        break

                    print("booking id verification failed!")

                while True:


                    print("\n===================UPDATE=================")
                    print("1 : members")
                    print("2 : booking date")
                    print("3 : booking time")
                    print("4 : booking status")
                    print("5 : exit")
                    ch = input("enter choice : ")
                    if not ch.isdigit():
                        print("invalid choice! please enter number")
                        continue
                    choice = int(ch)
                    if choice == 5:
                        print("---exit---")
                        break
                    if choice not in [1, 2, 3, 4]:
                        print("invalid choice")
                        continue

                    updated = False

                    if choice == 1:
                        while True:
                            members1 = input("enter current members : ")
                            if str(i["members"]) == members1.strip():
                                break

                            print("members not found! enter again")
                        members2 = input("enter new members : ")
                        
                        if members2.isdigit() and int(members2) > 0:
                            members = int(members2)
                            table_category = i["table_category"]

                            if table_category == "2_seater" and members <= 2:
                                i["members"] = members
                                updated = True
                        
                            elif table_category == "4_seater" and members <= 4:
                                i["members"] = members
                                updated = True
                            elif table_category == "6_seater" and members <= 6:
                                i["members"] = members
                                updated = True
                            elif table_category == "large_table" and members > 6:
                                i["members"] = members
                                updated = True
                            else:
                                print("invalid members according to table")
                            if updated:
                                print("save members successfully")

                        else:
                            print("invalid members")

                            
                    elif choice == 2:
                        while True:
                            date1 = input("enter current booking date : ")
                            if i["booking_date"] == date1.strip():
                                break
                            print("booking date not found! enter again")
                        date2 = input("enter new booking date : ")
                        try:
                            date_obj=datetime.datetime.strptime(date2, "%d-%m-%Y").date()
                            if date_obj < datetime.date.today():
                                print("past date booking not allowed")

                            else:
                                i["booking_date"] = date2
                                print("save booking date successfully")

                        except ValueError:
                            print("invalid booking date")
                    elif choice == 3:
                        while True:
                            time1 = input("enter current booking time : ")
                            if i["booking_time"] == time1.strip():
                                break

                            print("booking time not found! enter again")
                        time2 = input("enter new booking time : ")
                        try:
                            datetime.datetime.strptime(time2, "%I:%M %p")
                            i["booking_time"] = time2
                            updated = True
                            print("save booking time successfully")
                        except ValueError:
                            print("invalid booking time")
                    elif choice == 4:
                        while True:
                            status1 = input("enter current booking status : ")
                            if i["booking_status"] == status1.strip():
                                break
                            print("booking status not found! enter again")
                        status2 = input("enter new booking status : ")
                        if status2 in ["confirmed", "waiting", "cancelled"]:
                            old_status = i["booking_status"]
                            table_category = i["table_category"]
                            freed_table = i.get("table_number")

                            if status2 == "confirmed":

                                if category == "waiting_list":

                                    first_booking = None

                                    for j in data["waiting_list"]:

                                        if ( j["table_category"] == table_category
                                            and j["booking_date"] == i["booking_date"]
                                            and j["booking_time"] == i["booking_time"]
                                            and j["booking_status"] == "waiting"):
                                            first_booking = j
                                            break

                                    if first_booking is not i:
                                        print("Please confirm earlier waiting booking first")

                                    else:

                                        available_table = None

                                        for table_no in range(1, 6):

                                            booked = False

                                            for j in data[table_category]:

                                                if (j["table_number"] == table_no
                                                    and j["booking_date"] == i["booking_date"]
                                                    and j["booking_time"] == i["booking_time"]
                                                    and j["booking_status"] == "confirmed"):
                                                    booked = True
                                                    break

                                            if not booked:
                                                available_table = table_no
                                                break

                                        if available_table is not None:

                                            data["waiting_list"].remove(i)

                                            i["table_number"] = available_table
                                            i["booking_status"] = "confirmed"

                                            data[table_category].append(i)

                                            updated = True

                                            print("booking confirmed successfully")
                                            print("Table Number:", available_table)

                                        else:
                                            print("No table available")

                                else:
                                    print("booking is already in table category")

                            elif status2 == "waiting":

                                if category != "waiting_list":

                                    i["booking_status"] = "waiting"
                                    i["table_number"] = None

                                    data[category].remove(i)
                                    data["waiting_list"].append(i)

                                    updated = True

                                    print("booking moved to waiting list successfully")

                                else:
                                    print("booking is already in waiting list")

                            elif status2 == "cancelled":

                                i["booking_status"] = "cancelled"
                                i["table_number"] = None

                                updated = True

                                print("booking cancelled successfully")
                                if old_status == "confirmed" and freed_table is not None:

                                    for j in data["waiting_list"]:

                                        if (j["table_category"] == table_category
                                            and j["booking_date"] == i["booking_date"]
                                            and j["booking_time"] == i["booking_time"]
                                            and j["booking_status"] == "waiting"):

                                            j["table_number"] = freed_table
                                            j["booking_status"] = "confirmed"

                                            data["waiting_list"].remove(j)
                                            data[table_category].append(j)

                                            print("waiting booking confirmed successfully")
                                            print("Table Number:", freed_table)

                                            break

                        else:
                            print("invalid booking status")

            
                    if updated:

                        update_time = datetime.datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")

                        i["update_time"] = update_time

                        with open(path1, "w") as file:
                            json.dump(data, file, indent=4)

                        print("data update successfully")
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


# ob = Update_table()
# ob.update_table()