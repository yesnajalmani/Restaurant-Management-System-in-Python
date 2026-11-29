
import json
import os

path = r"C:\Users\hp\OneDrive\Pictures\Desktop\project python\resturant_management\json\staff.json"
path1 = os.path.join(path)


class Show:

    def show_staff(self):

        try:
            with open(path1, "r") as file:
                data = json.load(file)

            print("==========================================💫 ALL STAFF MEMBERS 💫===========================================================")

            print("=" * 120)
            print(f"{'SR.NO':<10} {'UUID':<10} {'Name':<15} {'AGE':<10} {'CONTACT NO.':<15} {'EMAIL':<25} {'EXPERIENCE':<15} {'SIGNUP TIME':<20}")
            print("-" * 120)

            for i in data:

                print(f"{i['SR.NO']:<10} {i['uuid']:<10} {i['name']:<15} {i['age']:<10} {i['contact_number']:<15} {i['email']:<25} {i['experience']:<15} {i['signup_time']:<20}")

                # print("Address:", i.get("address", "Not added"))
                # print("Second Number:", i.get("number", "Not added"))
                # print("Qualification:", i.get("qualification", "Not added"))
                # print("Signup Time:", i["signup_time"])
                # print("Add Time:", i.get("add_time", "Not added"))

                print("-" * 120)

        except Exception as e:
            print("Staff file not found!", e)


# ob=Show()
# ob.show_staff()