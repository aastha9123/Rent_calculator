rent = int(input("Enter your hostel/flat rent = "))
food = int(input("Enter the amount of food ordered ="))
electricity = int(input("Enter the total of electricity spend ="))
chargeper_unit = int(input("Enter the charge per unit ="))
person = int(input("Enter the number of person living in hostel/flat room = "))

total_bill = electricity* chargeper_unit

output = food+ rent+ total_bill/ person

print("Each person will pay =", output)


