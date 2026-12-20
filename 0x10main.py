conversion_choice = input("Welcome to the simple unit converter! Choose a conversion type:\n1. Kilometers to Miles\n2. Celsius to Fahrenheit\n3. Grams to Pounds\nEnter your choice (1/2/3): ")
 

if conversion_choice == "1":
    value = float(input("Enter the distance in kilometers: "))
    result = value * 0.6213711
    print(f"{value} km is equal to {result:.2f} miles.")
elif conversion_choice == "2":
    value = float(input("Enter the temperature in Celsius: "))
    result = value * 9 / 5 + 32
    print(f"{value}°C is equal to {result:.1f}°F.")
elif conversion_choice == "3":
    value = float(input("Enter the weight in grams: "))
    result = value * 0.00220462
    print(f"{value} g is equal to {result:.2f} lbs.")
