print("===== Rent & Room Expense Calculator =====")

# Get details from user
rent = float(input("Enter monthly rent: "))
electricity = float(input("Enter electricity bill: "))
water = float(input("Enter water bill: "))
maintenance = float(input("Enter maintenance charges: "))
people = int(input("Enter number of people: "))

# Calculate total expenses
total_expense = rent + electricity + water + maintenance

# Calculate expense per person
per_person = total_expense / people

# Display result
print("\n===== Expense Summary =====")
print("Monthly Rent:", rent)
print("Electricity Bill:", electricity)
print("Water Bill:", water)
print("Maintenance:", maintenance)
print("Total Expense:", total_expense)
print("Expense Per Person:", round(per_person, 2))