
import json
import datetime
import os
import uuid
import math

path = r"C:\Users\hp\OneDrive\Pictures\Desktop\project python\resturant_management\json\bills.json"

path1 = os.path.join(path)


class Generate_bill:

    def generate_bill(self, email):
        sr_no=0

        while True:

            try:

                if os.path.exists(path1):
                    with open(path1, "r") as file:
                        data = json.load(file)
                else:
                    data = []

                order_path = r"C:\Users\hp\OneDrive\Pictures\Desktop\project python\resturant_management\json\orders.json"

                with open(order_path, "r") as file:
                    order_data = json.load(file)

            except Exception as e:
                print("Something went wrong:", e)
                return

            print("=========== GENERATE CUSTOMER BILL ===========")

            order_id = input("enter order id for verification : ").strip()

            if not order_id.isdigit():
                print("invalid order id")
                continue

            found = False

            for i in order_data:

                if str(i["order_id"]) == order_id:

                    found = True
                    bill_found = False

                    for j in data:

                        if str(j["order_id"]) == order_id:
                            bill_found = True
                            break

                    if bill_found:
                        print("bill already generated for this order!")
                        break

                    subtotal = float(i["total_amount"])

                    gst = round(subtotal * 5 / 100, 2)
                    while True:

                        try:

                            discount = float(input("enter discount amount : "))

                            if not math.isfinite(discount):
                                print("invalid discount amount")
                                continue

                            if discount < 0:
                                print("discount cannot be negative")

                            elif discount > subtotal:
                                print("discount cannot be greater than subtotal")

                            else:
                                break

                        except ValueError:
                            print("invalid discount amount")

                    total_amount = round(subtotal + gst - discount, 2)


                    bill_id = "BILL" + str(int(uuid.uuid4().hex[:4], 16))

                    bill_time = datetime.datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")

                    while True:

                        payment_mode = input( "enter payment mode (cash/upi/card) : ").strip().lower()

                        if payment_mode in ["cash", "upi", "card"]:
                            break

                        else:
                            print("invalid payment mode")

                    while True:

                        payment_status = input("enter payment status (paid/unpaid) : ").strip().lower()

                        if payment_status in ["paid", "unpaid"]:
                            break

                        else:
                            print("invalid payment status")
                    sr_no+=1
                    dic = {
                        "sr_no":sr_no,
                        "bill_id": bill_id,
                        "order_id": i["order_id"],
                        "staff_email": email,
                        "customer_name": i["customer_name"],
                        "table_number": i["table_number"],
                        "order_items": i["order_items"],
                        "subtotal": subtotal,
                        "gst": gst,
                        "discount": discount,
                        "total_amount": total_amount,
                        "payment_mode": payment_mode,
                        "payment_status": payment_status,
                        "bill_time": bill_time

                    }

                    data.append(dic)

                    # Save Bill

                    try:

                        with open(path1, "w") as file:
                            json.dump(data, file, indent=4)

                    except Exception as e:
                        print("Bill save error:", e)
                        data.remove(dic)
                        break

                    # Display Bill

                    print("\n========== CUSTOMER BILL ==========")

                    print("Sr. No:", dic["sr_no"])
                    print("Bill ID:", bill_id)
                    print("Order ID:", order_id)
                    print("Staff Email:", email)
                    print("Customer:", i["customer_name"])
                    print("Table Number:", i["table_number"])

                    print("\n---------- FOOD ITEMS ----------")

                    for item in i["order_items"]:

                        print(
                            item["item_name"],
                            item["food_size"],
                            "x", item["quantity"],
                            "=", item["item_total"]
                        )

                    print("\nSubtotal:", subtotal)
                    print("GST (5%):", gst)
                    print("Discount:", discount)
                    print("Grand Total:", total_amount)

                    print("Payment Mode:", payment_mode)
                    print("Payment Status:", payment_status)
                    print("Bill Time:", bill_time)

                    print("\nbill generated successfully")

                    break

            if not found:
                print("order id verification failed!")

            # Generate Another Bill

            while True:

                print("\n1 : generate another bill")
                print("2 : back to menu")

                choice = input("enter choice : ")

                if choice == "1":
                    break

                elif choice == "2":
                    return

                else:
                    print("invalid choice")


# ob = Generate_bill()
# ob.generate_bill("afreen@gmail.com")