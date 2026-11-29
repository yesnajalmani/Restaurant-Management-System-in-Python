import json
import os

path = r"C:\Users\hp\OneDrive\Pictures\Desktop\project python\resturant_management\json\inventory.json"
path1 = os.path.join(path)


class Show_stock:

    def show_stock(self):

        try:

            with open(path1, "r") as file:
                data = json.load(file)

            print("\n========================== 💫 ALL AVAILABLE STOCK 💫 ==========================")

            print("=" * 120)

            print(
                f"{'SR.NO':<10} "
                f"{'ITEM ID':<15} "
                f"{'ITEM NAME':<20} "
                f"{'QUANTITY':<15} "
                f"{'UNIT':<12} "
                f"{'PRICE':<15} "
                f"{'TOTAL PRICE':<15}"
            )

            print("-" * 120)

            if not data:
                print("No stock available!")

            else:

                for i in data:

                    print(
                        f"{i['sr_no']:<10} "
                        f"{i['item_id']:<15} "
                        f"{i['item_name']:<20} "
                        f"{i['quantity']:<15} "
                        f"{i['unit']:<12} "
                        f"{i['price']:<15} "
                        f"{i['total_price']:<15}"
                    )

                    print("-" * 120)

                total_items = len(data)

                total_stock_value = sum(
                    i["total_price"] for i in data
                )

                print("\n========== STOCK SUMMARY ==========")

                print("Total Stock Items:", total_items)
                print("Total Stock Value: Rs.", total_stock_value)

                print("=" * 120)

        except Exception as e:

            print("Stock file not found! : ", e)


# ob = Show_stock()
# ob.show_stock()