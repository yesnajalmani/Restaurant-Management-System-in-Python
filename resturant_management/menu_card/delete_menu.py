import json
import datetime
import os


path = r"C:\Users\hp\OneDrive\Pictures\Desktop\project python\resturant_management\json\menu.json"
path1 = os.path.join(path)


class Delete_menu:

    def delete_menu(self):

        try:
            while True:

                with open(path1, "r") as file:
                    data = json.load(file)
                print("\n========== DELETE MENU ==========")
                print("1 : item_id")
                print("2 : item_name")
                print("3 : exit")

                ch = input("enter choice : ")

                if not ch.isdigit():
                    print("invalid choice")
                    continue

                choice = int(ch)

                if choice == 1:
                    search = input("enter item id : ")

                    if not search.isdigit():
                        print("invalid item id")
                        continue

                elif choice == 2:
                    search = input("enter item name : ").strip()

                    if not search:
                        print("item name cannot be empty")
                        continue

                elif choice == 3:
                    print("exit")
                    return

                else:
                    print("invalid choice")
                    continue

                found = False

                for category in data:

                    for i in data[category]:

                        if choice == 1 and int(i["item_id"]) == int(search) or choice == 2 and i["item_name"].lower() == search.lower():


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