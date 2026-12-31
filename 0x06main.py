age = int(input("Enter your age: "))

if age <= 13:
    print("Ticket price is $5.")
elif age > 13 and age <= 17:
    print("Ticket price is $7.")
elif age >= 18 and  age < 64:
    print("Ticket price is $10")
else: #  65 and above
    print("Ticket price is $6")
