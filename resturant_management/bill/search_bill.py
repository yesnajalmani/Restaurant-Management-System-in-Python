import json
import os

path = r"C:\Users\hp\OneDrive\Pictures\Desktop\project python\resturant_management\json\bills.json"
path1 = os.path.join(path)


class Search_bill:

    def search_bill(self):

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

        while True:

            print("\n=========: SEARCH BILL :=========")

            bill_id = input("Enter bill ID : ").strip()

            found = False

            for i in data:

                if i["bill_id"].lower() == bill_id.lower():

                    print("\n========== BILL DETAILS ==========")

                    print("Sr. No :", i["sr_no"])
                    print("Bill ID :", i["bill_id"])
                    print("Order ID :", i["order_id"])
                    print("Staff Email :", i["staff_email"])
                    print("Customer Name :", i["customer_name"])
                    print("Table Number :", i["table_number"])

                    print("\n----------- ORDER ITEMS -----------")

                    for item in i["order_items"]:

                        print("Item Name :", item["item_name"])
                        print("Food Size :", item["food_size"])
                        print("Price :", item["price"])
                        print("Quantity :", item["quantity"])
                        print("Item Total :", item["item_total"])

                        print("-----------------------------------")

                    print("Subtotal :", i["subtotal"])
                    print("GST :", i["gst"])
                    print("Discount :", i["discount"])
                    print("Total Amount :", i["total_amount"])

                    print("Payment Mode :", i["payment_mode"])
                    print("Payment Status :", i["payment_status"])
                    print("Bill Time :", i["bill_time"])

                    print("===================================")

                    found = True
                    break

            if not found:
                print("------ Bill not found ------")

            while True:

                print("\n1 : Search again")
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


# ob = Search_bill()
# ob.search_bill()