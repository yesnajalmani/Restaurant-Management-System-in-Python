import json
import os

path = r"C:\Users\hp\OneDrive\Pictures\Desktop\project python\resturant_management\json\menu.json"
path1 = os.path.join(path)


class Search_menu:

    def search_menu(self):
        try:
            with open(path1, "r") as file:
                data = json.load(file)

            while True:

                print("=========: 💫SEARCH MENU💫 :=========")

                item_name = input("enter item name : ").strip()

                if not item_name:
                    print("item name cannot be empty")
                    continue

                found = False

                for category in data:

                    for i in data[category]:

                        if i["item_name"].lower() == item_name.lower():

                            print("\n" + "=" * 100)
                            print(f"                         💫 {category.upper()} 💫  ")
                            print("=" * 100)

                            print(f"{'s.no':<10}"
                                f"{'Item ID':<20}"
                                f"{'Item Name':<30}"
                                f"{'Half Price':<20}"
                                f"{'Full Price':<20}")

                            print("-" * 100)

                            print(f"{i['s.no']:<10}"
                                f"{i['item_id']:<20}"
                                f"{i['item_name']:<30}"
                                f"{i['item_half_price']:<20}"
                                f"{i['item_full_price']:<20}")

                            print("=" * 100)
                            found = True
                            break

                    if found:
                        break

                if not found:
                    print("------data not found-----")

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
                        print("back to menu")
                        return

                    else:
                        print("invalid choice")

        except Exception as e:
            print("error :", e)


# ob=Search_menu()
# ob.search_menu()