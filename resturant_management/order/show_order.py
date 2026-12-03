import json
path = r"C:\Users\hp\OneDrive\Pictures\Desktop\project python\resturant_management\json\orders.json"

class Show_order:

    def show_order(self):
        try:
            with open(path, "r") as file:
                data = json.load(file)

            print("==========================================💫 ALL ORDERS 💫===========================================================")

            print("=" * 150)
            print(f"{'SR.NO':<10} {'ORDER ID':<40} {'CUSTOMER NAME':<20}  {'TOTAL AMOUNT':<15} {'STATUS':<15} {'ORDER TIME':<20}")
            print("-" * 150)

            for i in data:

                print(f"  {i['sr_no']:<10} {i['order_id']:<40} {i['customer_name']:<20}  {i['total_amount']:<15} {i['status']:<15} {i['order_time']:<20}")

                print("-" * 150)

                print("ORDER ITEMS :")

                for item in i["order_items"]:
                    print(f"    {item['item_name']:<20} Size: {item['food_size']:<10} Price: {item['price']:<10}  Quantity: {item['quantity']:<10}  Total: {item['item_total']}")

                print("=" * 150)

        except Exception as e:
            print("Order file not found! : ", e)


# ob = Show_order()
# ob.show_order()