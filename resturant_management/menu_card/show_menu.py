
import json
import os

path = r"C:\Users\hp\OneDrive\Pictures\Desktop\project python\resturant_management\json\menu.json"
path1 = os.path.join(path)


class Show_menu:

    def show_menu(self):
        # try:
        #     with open("resturant_management/json/menu.json", "r") as file:
        #         data = json.load(file)
        #         print("==========================================💫 MENU CARD 💫===========================================================")

        #     for category in data:
        #         print("=" * 100)
        #         print(f"                                             {                category                        }                ")
        #         print("=" * 100)

        #         print(f"    {'s.no':<10}{'Item ID':<20}{'Item Name':<30}{'Half Price':<30}{'Full Price':<30}")
        #         print("-" * 100)
        #         for i in data[category]:
        #             print(f"    {i['s.no']:<10}{i['item_id']:<20}{i['item_name']:<30}{i['item_half_price']:<30}{i['item_full_price']:<30}")

        #             # print(i)
        # except Exception as e:
        #     print("item not found not found!",e)
        
        try:
            with open(path1, "r") as file:
                data = json.load(file)

            while True:

                print("\n========== 💫 FOOD CATEGORIES 💫 ==========")

                categories = list(data.keys())

                for index, category in enumerate(categories, start=1):
                    print(f"{index} : {category}")

                print(f"{len(categories)+1} : Show All Menu")
                print(f"{len(categories)+2} : Exit")

                ch = input("\nEnter category choice : ")

                if not ch.isdigit():
                    print("invalid choice! please enter number")
                    continue

                choice = int(ch)

                if 1 <= choice <= len(categories):

                    category = categories[choice-1]

                    print("\n" + "=" * 100)
                    print(f"                                       💫 {category.upper()} 💫                                                           ")
                    print("=" * 100)

                    print(f"{'s.no':<10}{'Item ID':<20}{'Item Name':<30}{'Half Price':<20}{'Full Price':<20}")

                    print("-" * 100)

                    if data[category]:

                        for i in data[category]:

                            print(f"{i['s.no']:<10}{i['item_id']:<20}{i['item_name']:<30}{i['item_half_price']:<20}{i['item_full_price']:<20}")

                    else:
                        print("No food items available in this category")

                elif choice == len(categories)+1:

                    for category in categories:

                        print("\n" + "=" * 100)
                        print(f"                                   💫 {category.upper()} 💫                                ")
                        print("=" * 100)

                        print(f"{'s.no':<10}{'Item ID':<20}{'Item Name':<30}{'Half Price':<20}{'Full Price':<20}")

                        print("-" * 100)

                        if data[category]:

                            for i in data[category]:

                                print(f"{i['s.no']:<10}{i['item_id']:<20}{i['item_name']:<30}{i['item_half_price']:<20}{i['item_full_price']:<20}")

                        else:
                            print("No food items available in this category")

                elif choice == len(categories)+2:

                    print("Exit Show Menu")
                    break

                else:
                    print("invalid choice")

        except Exception as e:
            print("item not found! : ", e)


# ob=Show_menu()
# ob.show_menu()