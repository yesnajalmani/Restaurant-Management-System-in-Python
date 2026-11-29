
import json
import datetime
import os

path = r"C:\Users\hp\OneDrive\Pictures\Desktop\project python\resturant_management\json\inventory.json"
path1 = os.path.join(path)


class Delete_stock:

    def delete_stock(self):

        while True:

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

                print("\n========== DELETE STOCK ==========")

                item_id = input("Enter stock item ID : ")

                if not item_id.isdigit():
                    print("Invalid item ID")
                    continue

                found = False

                for i in data:

                    if int(i["item_id"]) == int(item_id):

                        found = True

                        print("\n========== STOCK DETAILS ==========")

                        print("Sr. No:", i["sr_no"])
                        print("Item ID:", i["item_id"])
                        print("Stock Name:", i["item_name"])
                        print("Quantity:", i["quantity"], i["unit"])
                        print("Price:", i["price"])
                        print("Total Price:", i["total_price"])

                        confirm = input(
                            "\nAre you sure you want to delete this stock? (yes/no): "
                        ).strip().lower()

                        if confirm == "yes":

                            data.remove(i)

                            # Update Sr. No.

                            for index, item in enumerate(data, start=1):
                                item["sr_no"] = index

                            try:

                                with open(path1, "w") as file:
                                    json.dump(data, file, indent=4)

                                print("\nStock deleted successfully!")

                                delete_time = datetime.datetime.now().strftime(
                                    "%d-%m-%Y %I:%M:%S %p"
                                )

                                print("Delete Time:", delete_time)

                            except Exception as e:
                                print("Something went wrong:", e)

                        elif confirm == "no":

                            print("Stock deletion cancelled")

                        else:
                            print("Invalid confirmation")

                        break

                if not found:
                    print("Stock item not found!")
            except Exception as e:
                print("something wents wrong : ",e)
            try:

                while True:

                    print("\n1 : Delete another stock")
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

# ob = Delete_stock()
# ob.delete_stock()
