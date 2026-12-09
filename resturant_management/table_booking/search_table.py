
import json
import os

path = r"C:\Users\hp\OneDrive\Pictures\Desktop\project python\resturant_management\json\table_booking.json"
path1 = os.path.join(path)


class Search_table:

    def search_table(self):

        try:
            while True:
                with open(path1, "r") as file:
                    data = json.load(file)
                print("\n=========: search data :=========")

                booking_id = input("enter booking id : ")

                if not booking_id.isdigit():
                    print("invalid booking id")
                    continue
                booking_id = int(booking_id)

                found = False

                for category in data:

                    for i in data[category]:

                        if int(i["booking_id"]) == (booking_id):
                            found= True

                            print("\n" + "=" * 55)
                            print("              BOOKING DETAILS")
                            print("=" * 55)

                            print(f"{'Booking ID':<22}: {i['booking_id']}")
                            print(f"{'Table Number':<22}: {i.get('table_number', 'Not Assigned')}")
                            print(f"{'Table Category':<22}: {i['table_category']}")
                            print(f"{'Members':<22}: {i['members']}")
                            print(f"{'Booking Date':<22}: {i['booking_date']}")
                            print(f"{'Booking Time':<22}: {i['booking_time']}")
                            print(f"{'Booking Status':<22}: {i['booking_status']}")
                            print(f"{'Add Time':<22}: {i['add_time']}")

                            print("=" * 55)

                            break

                    if found:
                        break

                if not found:
                    print("------data not found-----")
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