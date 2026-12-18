conversion_type =input("Welcome to the Simple Unit Converter! Choose a conversion type:\n1. Kilometers to Miles\n2. Celsius to Fahrenheit\n3. Grams to Pounds\nEnter your choice (1/2/3): ")


Number = float(input("Enter the number to convert: "))

if conversion_type == "1":
    result = Number * 0.6213711
    print(f"{Number} km is equal to {result:.2f} miles.")
elif conversion_type == "2":
    result = Number * 9/5 + 32
    print(f"{Number}°C is equal to {result:.1f}°F")
elif conversion_type == "3":
    result = Number * 0.00220462
    print(f"{Number} g is equal to {result:.2f} lbs.")
else:
    print("Invalid choice. Please select 1, 2, or 3.")
