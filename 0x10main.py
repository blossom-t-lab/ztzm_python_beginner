print("Welcome to the Simple Unit Converter!")
option = input("Choose a conversion type:\n1. Kilometers to Miles\n2. Celsius to Fahrenheit\n3. Grams to Pounds\n")



conversion_type = input("Enter your choice (1/2/3): ")

if conversion_type == "1":
    number = float(input("Enter distance in kilometers: "))
    result = number * 0.6213711
    print(f"{number:.1f} km is equal to {result:.2f} miles.")
elif conversion_type == "2":
    number = float(input("Enter temperature in Celsius: "))
    result = number * 9 / 5 + 32
    print(f"{number:.1f}°C is equal to {result:.1f}°F.")
elif conversion_type == "3":
    number = float(input("Enter weight in grams: "))
    result = number * 0.00220462
    print(f"{number:.1f} g is equal to {result:.2f} lbs.")
else:
    print("Invalid choice. Please select 1, 2, or 3.")
