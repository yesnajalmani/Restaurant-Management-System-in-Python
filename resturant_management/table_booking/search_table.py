
import json
import os

path = r"C:\Users\hp\OneDrive\Pictures\Desktop\project python\resturant_management\json\table_booking.json"
path1 = os.path.join(path)


class Search_table:

    def search_table(self):

        try:

            with open(path1, "r") as file:
                data = json.load(file)

            while True:

                print("=========: search data :=========")

                booking_id = input("enter booking id : ")

                if not booking_id.isdigit():
                    print("invalid booking id")
                    continue
                booking_id = int(booking_id)

                found = False

                for category in data:

                    for i in data[category]:

                        if int(i["booking_id"]) == int(booking_id):

                            print("\n========== BOOKING DETAILS ==========")
                            print("Booking ID:", i["booking_id"])
                            print("Table Number:", i["table_number"])
                            print("Customer Email:", i["customer_email"])
                            print("Table Category:", i["table_category"])
                            print("Members:", i["members"])
                            print("Booking Date:", i["booking_date"])
                            print("Booking Time:", i["booking_time"])
                            print("Booking Status:", i["booking_status"])
                            print("Add Time:", i["add_time"])

                            found = True
                            break

                    if found:
                        break

                if not found:
                    print("------data not found-----")
        except Exception as e:
                    print("Something went wrong : ", e)
        try:
            while True:

                print("\n1 : search again")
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
            print("errror : ", e)


# ob = Search_table()
# ob.search_table()