age = 15  # change this to test other ages

if age < 13:
    price = 5    # children
elif age < 18:
    price = 7    # teenagers 13-17
elif age < 65:
    price = 10   # adults 18-64
else:
    price = 6    # seniors 65+

print(f"Ticket price is ${price}.")
