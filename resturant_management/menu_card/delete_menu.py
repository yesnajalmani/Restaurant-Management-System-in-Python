import json
import datetime
import os
import getpass

path = r"C:\Users\hp\OneDrive\Pictures\Desktop\project python\resturant_management\json\menu.json"
path1 = os.path.join(path)

admin_path = r"C:\Users\hp\OneDrive\Pictures\Desktop\project python\resturant_management\json\admin.json"


class Delete_menu:

    def delete_menu(self):

        try:
            with open(admin_path, "r") as file:
                admin_data = json.load(file)

            found = False

            while True:

                email = input("enter admin email : ")

                for i in admin_data:

                    if i["email"].lower() == email.lower() and i["role"] == "admin":
                        found = True
                        break

                if found:
                    break

                else:
                    print("invalid admin email")

            while True:

                password = getpass.getpass("enter admin password : ")

                found = False

                for i in admin_data:

                    if i["email"] == email and i["password"] == password:
                        found = True
                        break

                if found:
                    break

                else:
                    print("invalid admin password")

            with open(path1, "r") as file:
                data = json.load(file)

            while True:

                item_id = input("enter item id : ")

                if not item_id.isdigit():
                    print("invalid item id")
                    continue

                item_id = int(item_id)
                found = False

                for category in data:

                    for i in data[category]:

                        if int(i["item_id"]) == item_id:

                            print("\nitem details : ", i)

                            while True:

                                confirm = input("are you sure you want to delete? (yes/no) : ").lower()

                                if confirm == "yes":

                                    data[category].remove(i)
                                    found = True

                                    with open(path1, "w") as file:
                                        json.dump(data, file, indent=4)

                                    print("delete data successfully")

                                    delete_time = datetime.datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")
                                    print("Delete Time:", delete_time)

                                    break

                                elif confirm == "no":

                                    found = True
                                    print("delete cancelled")
                                    break

                                else:
                                    print("invalid choice! enter yes or no")

                            break

                    if found:
                        break

                if not found:
                    print("data not found")
        except Exception as e:
            print("Something went wrong : ", e)
        try:
                while True:

                    print("\n1 : delete again")
                    print("2 : back to menu (exit)")

                    ch = input("enter choice : ")

                    if not ch.isdigit():
                        print("invalid choice! please enter number")
                        continue

                    choice = int(ch)

                    if choice == 1:
                        break

                    elif choice == 2:
                        print("exit")
                        return

                    else:
                        print("invalid choice")

        except Exception as e:
            print("error :", e)


# ob=Delete_menu()
# ob.delete_menu()