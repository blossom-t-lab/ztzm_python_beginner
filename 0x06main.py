age = int(input("Enter your age: "))

if age < 13:
    print("Ticket price is $5.")
elif age < 18:
    print("Ticket price is $7.")
elif age < 65:
    print("Ticket price is $10.")
else:  # 65 and above
    print("Ticket price is $6.")
