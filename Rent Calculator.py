rent = int(input("Enter the Hostel Rent :"))
food = int(input("Enter the amount of food ordered:"))
electricity_spend = int(input("Enter the total electricity_spend:"))
charge_per_unit = int(input("Enter the charge_per_unit :"))
persons=int(input("Enter the no of person in room:"))


total_bill = electricity_spend*charge_per_unit
output = (food + rent + total_bill)
print("Each person will pay",output)