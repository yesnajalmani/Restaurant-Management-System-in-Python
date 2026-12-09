import json
import datetime
import os

path = r"C:\Users\hp\OneDrive\Pictures\Desktop\project python\resturant_management\json\orders.json"
path1 = os.path.join(path)


class Delete_order:

    def delete_order(self):
        while True:
            try:

                with open(path1, "r") as file:
                    data = json.load(file)
                while True:
                    order_id = input("enter order id : ")
                    if not order_id.isdigit():
                        print("invalid order id! please enter again")
                        continue


                    found = False

                    for i in data:

                        if int(i["order_id"]) == int(order_id):
                            data.remove(i)
                            found = True
                            break

                    if found:
                        break
                    else:
                        print("order not found! please enter again")
                for index, item in enumerate(data, start=1):
                    item["sr_no"] = index

                with open(path1, 'w') as file:
                    json.dump(data, file, indent=4)

                print("delete order successfully")

                delete_time = datetime.datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")
                print(delete_time)   
            except Exception as e :
                print("something wents wrong : ",e)
            try:

                while True:

                    print("\n1 : delete again")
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


# ob = Delete_order()
# ob.delete_order()