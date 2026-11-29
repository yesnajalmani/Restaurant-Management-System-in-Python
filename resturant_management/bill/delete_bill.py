import json
import datetime
import os

path = r"C:\Users\hp\OneDrive\Pictures\Desktop\project python\resturant_management\json\bills.json"
path1 = os.path.join(path)


class Delete_bill:

    def delete_bill(self):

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

            if not data:
                print("No bills available!")
                return

            print("\n========== DELETE BILL ==========")

            bill_id = input("Enter bill ID : ").strip()

            found = False

            for i in data:

                if i["bill_id"].lower() == bill_id.lower():

                    found = True

                    print("\n========== BILL DETAILS ==========")

                    print("Bill ID:", i["bill_id"])
                    print("Order ID:", i["order_id"])
                    print("Customer Name:", i["customer_name"])
                    print("Table Number:", i["table_number"])
                    print("Total Amount:", i["total_amount"])
                    print("Payment Status:", i["payment_status"])

                    confirm = input(
                        "\nAre you sure you want to delete this bill? (yes/no): "
                    ).strip().lower()

                    if confirm == "yes":

                        data.remove(i)

                        try:

                            with open(path1, "w") as file:
                                json.dump(data, file, indent=4)

                            print("\nBill deleted successfully!")

                            delete_time = datetime.datetime.now().strftime(
                                "%d-%m-%Y %I:%M:%S %p"
                            )

                            print("Bill Delete Time:", delete_time)

                        except Exception as e:
                            print("Something went wrong:", e)

                    elif confirm == "no":

                        print("Bill deletion cancelled")

                    else:
                        print("Invalid confirmation")

                    break

            if not found:
                print("Bill not found")

            while True:

                print("\n1 : Delete another bill")
                print("2 : Back to menu")

                ch = input("Enter choice : ")

                if not ch.isdigit():
                    print("Invalid choice! Please enter number")
                    continue

                choice = int(ch)

                if choice == 1:
                    break

                elif choice == 2:
                    return

                else:
                    print("Invalid choice")


# ob = Delete_bill()
# ob.delete_bill()