
import json
import os

path = r"C:\Users\hp\OneDrive\Pictures\Desktop\project python\resturant_management\json\orders.json"
path1 = os.path.join(path)


class Search_order:

    def search_order(self):
        try:
            with open(path1, "r") as file:
                data = json.load(file)
        except Exception as e:
            print("Something went wrong:", e)
            return

        try:
            while True:

                print("=========: search order :=========")

                order_id = input("enter order id : ")
                if not order_id.isdigit():
                    print("invalid order id")
                    continue

                found = False

                for i in data:

                    if int(i["order_id"]) == int(order_id):

                        print("\n========== ORDER DETAILS ==========")
                        print("Sr. No:", i["sr_no"])
                        print("Order ID:", i["order_id"])
                        print("Customer Name:", i["customer_name"])
                        print("Table Number:", i["table_number"])

                        print("\n========== ORDER ITEMS ==========")

                        for item in i["order_items"]:

                            print("Item Name:", item["item_name"])
                            print("Food Size:", item["food_size"])
                            print("Price:", item["price"])
                            print("Quantity:", item["quantity"])
                            print("Item Total:", item["item_total"])
                            print("--------------------------")

                        print("Total Amount:", i["total_amount"])
                        print("Order Time:", i["order_time"])
                        print("Order Status:", i["status"])

                        found = True
                        break

                if not found:
                    print("------order not found-----")
        except Exception as e:
            print("something wents wrong : ",e)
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
            print("error : ",e)     



# ob = Search_order()
# ob.search_order()