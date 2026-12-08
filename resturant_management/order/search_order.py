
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

                print("\n" + "=" * 100)
                print(" " * 35 + "💫 SEARCH ORDER 💫")
                print("=" * 100)
                order_id = input("enter order id : ").strip()
                if not order_id.isdigit():
                    print("invalid order id")
                    continue

                found = False

                for i in data:

                    if int(i["order_id"]) == int(order_id):

                        print("\n" + "=" * 140)
                        print(" " * 60 + "💫 ORDER DETAILS 💫")
                        print("=" * 140)

                        print(f"{'Sr.No':<10}"
                              f"{'Order ID':<15}"
                              f"{'Customer Name':<25}"
                              f"{'Order Time':<30}"
                              f"{'Total Amount':<20}"
                              f"{'Order Status':<20}")

                        print("-" * 140)

                        print(f"{i['sr_no']:<10}"
                              f"{i['order_id']:<15}"
                              f"{i['customer_name']:<25}"
                              f"{i['order_time']:<30}"
                              f"{i['total_amount']:<20}"
                              f"{i['status']:<20}")
                        print("=" * 140)

                        print(f"{'Item Name':<25}"
                              f"{'Food Size':<15}"
                              f"{'Price':<15}"
                              f"{'Quantity':<15}")

                        print("-" * 140)

                        for item in i["order_items"]:

                            print(f"{item['item_name']:<25}"
                                  f"{item['food_size']:<15}"
                                  f"{item['price']:<15}"
                                  f"{item['quantity']:<15}")

                        found = True
                        break

                if not found:
                    print("------order not found-----")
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