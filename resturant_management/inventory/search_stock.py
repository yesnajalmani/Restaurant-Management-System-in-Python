import json
import os

path = r"C:\Users\hp\OneDrive\Pictures\Desktop\project python\resturant_management\json\inventory.json"
path1 = os.path.join(path)


class Search_stock:

    def search_stock(self):

        try:

            with open(path1, "r") as file:
                data = json.load(file)

        except Exception as e:
            print("Something went wrong:", e)
            return
        try:
            if not data:
                print("No stock available!")
                return

            while True:

                print("\n========== SEARCH STOCK ==========")

                item_id = input("Enter stock item ID : ")

                if not item_id.isdigit():
                    print("Invalid item ID")
                    continue

                found = False

                for i in data:

                    if int(i["item_id"]) == int(item_id):

                        print("\n========== STOCK DETAILS ==========")

                        print("Sr. No:", i["sr_no"])
                        print("Item ID:", i["item_id"])
                        print("Stock Name:", i["item_name"])
                        print("Quantity:", i["quantity"], i["unit"])
                        print("Price Per Unit:", i["price"])
                        print("Total Price:", i["total_price"])
                        print("Added By:", i["added_by"])
                        print("Add Time:", i["add_time"])

                        print("===================================")

                        found = True
                        break

                if not found:
                    print("------ Stock not found ------")

        except Exception as e:
            print("something wents wrong : ",e)
        try:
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
        except Exception as e:
            print("error : ",e)

# ob = Search_stock()
# ob.search_stock()