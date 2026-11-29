
import json
import os

path = r"C:\Users\hp\OneDrive\Pictures\Desktop\project python\resturant_management\json\bills.json"


class Show_bills:

    def show_bills(self, email, role):

        try:

            if os.path.exists(path):

                with open(path, "r") as file:
                    data = json.load(file)

            else:
                data = []

            print("========================================== 💫 ALL BILLS 💫 ==========================================================")

            print("=" * 150)

            print(f"{'SR.NO':<10} {'BILL ID':<40} {'CUSTOMER NAME':<20} {'TABLE NO.':<12} {'TOTAL AMOUNT':<15} {'PAYMENT STATUS':<15}")

            print("-" * 150)

            bill_found = False

            for i in data:

                # Staff can see only their own bills

                if role == "staff member" and i["staff_email"].lower() != email.lower():
                    continue

                bill_found = True

                print(
                    f"{i['sr_no']:<10} "
                    f"{i['bill_id']:<40} "
                    f"{i['customer_name']:<20} "
                    f"{i['table_number']:<12} "
                    f"{i['total_amount']:<15} "
                    f"{i['payment_status']:<15}"
                )

                print("-" * 150)

                print("BILL ITEMS :")

                for item in i["order_items"]:

                    print(
                        f"    {item['item_name']:<20} "
                        f"Size: {item['food_size']:<8} "
                        f"Price: {item['price']:<10} "
                        f"Quantity: {item['quantity']:<10} "
                        f"Total: {item['item_total']}"
                    )

                print("-" * 150)

                print("Subtotal :", i["subtotal"])
                print("GST :", i["gst"])
                print("Discount :", i["discount"])

                print(f"TOTAL BILL AMOUNT : Rs. {i['total_amount']}")

                print("Payment Mode :", i["payment_mode"])
                print("Payment Status :", i["payment_status"])
                print("Bill Time :", i["bill_time"])

                print("=" * 150)

            if not bill_found:
                print("No bills found!")

        except Exception as e:
            print("Bill file not found!", e)


# ob = Show_bills()
# ob.show_bills("afreen@gmail.com", "admin")