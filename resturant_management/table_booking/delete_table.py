import json
import datetime
import os
path = r"C:\Users\hp\OneDrive\Pictures\Desktop\project python\resturant_management\json\table_booking.json"
path1 = os.path.join(path)
class Delete_customer:
    def delete_customer(self):
        try:
            while True:
                
                try:
                    with open(path1, "r") as file:
                        data = json.load(file)
                    data.setdefault("waiting_list", [])
                except Exception as e:
                    print("Something went wrong:", e)
                    return
                booking_id = input("enter booking id : ")
                if not booking_id.isdigit():
                    print("invalid booking id")
                    continue
                booking_id = int(booking_id)
                found = False
                for category in data:
                    for i in data[category]:
                        if int(i["booking_id"]) == booking_id:
                            found = True
                            print("\n========== BOOKING DETAILS ==========")
                            print(i)
                            while True:
                                confirm = input("are you sure you want to delete? (yes/no) : ").lower()
                                if confirm == "yes":
                                    old_category = category
                                    old_status = i["booking_status"]
                                    table_category = i["table_category"]
                                    booking_date = i["booking_date"]
                                    booking_time = i["booking_time"]
                                    table_number = i.get("table_number")
                                    data[category].remove(i)
                                    print("delete data successfully")
                                    delete_time = datetime.datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")
                                    print("Delete Time:", delete_time)
                                    if (
                                        old_status == "confirmed"
                                        and old_category != "waiting_list"
                                        and table_number is not None
                                    ):

                                        for j in data["waiting_list"]:

                                            if (
                                                j["table_category"] == table_category
                                                and j["booking_date"] == booking_date
                                                and j["booking_time"] == booking_time
                                                and j["booking_status"] == "waiting"
                                            ):

                                                j["table_number"] = table_number
                                                j["booking_status"] = "confirmed"

                                                j["update_time"] = datetime.datetime.now().strftime(
                                                    "%d-%m-%Y %I:%M:%S %p"
                                                )

                                                data["waiting_list"].remove(j)
                                                data[table_category].append(j)

                                                print("\nWaiting list booking confirmed!")
                                                print("Booking ID:", j["booking_id"])
                                                print("Table Number:", table_number)

                                                break

                                    with open(path1, "w") as file:
                                        json.dump(data, file, indent=4)

                                    print("JSON data save successfully")

                                    break

                                elif confirm == "no":

                                    print("delete cancelled")
                                    break

                                else:
                                    print("invalid choice! enter yes or no")

                            break

                    if found:
                        break

                if not found:
                    print("data not found")
        except Exception as e:
                    print("Something went wrong : ", e)
        try:
            while True:

                print("\n1 : delete again")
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
# ob = Delete_customer()
# ob.delete_customer()