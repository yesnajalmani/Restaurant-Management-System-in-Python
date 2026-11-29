
import json

class Show_table:

    def show_table(self):
        try:
            with open("resturant_management/json/table_booking.json", "r") as file:
                data = json.load(file)

            print("==========================================💫 TABLE BOOKING 💫===========================================================")

            print("=" * 150)
            print(f"{'SR.NO':<10} {'BOOKING ID':<38} {'TABLE_NUMBER':<25} {'TABLE CATEGORY':<15} {'MEMBERS':<10} {'BOOKING DATE':<15} {'BOOKING TIME':<15} {'STATUS':<12}")
            print("-" * 150)

            for category in data:
                for i in data[category]:

                    print(f"{i['s.no']:<10} {str(i['booking_id']):<38} {i['table_number']:<25} {i['table_category']:<15} {i['members']:<10} {i['booking_date']:<15} {i['booking_time']:<15} {i['booking_status']:<12}")

        except Exception as e:
            print("Table booking file not found! : ", e)


# ob = Show_table()
# ob.show_table()