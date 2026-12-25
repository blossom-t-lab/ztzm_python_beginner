# Start with at least five cities
Visited_cities = {"New York", "London", "Tokyo", "Paris", "Sydney"}

# 1. Add a duplicate city (nothing changes)
Visited_cities.add("London")

# 2. Add a new city
Visited_cities.add("Jamaica")

# 3. Remove an existing city
Visited_cities.remove("Sydney")

# 4. Print all the cities
print("Visited Cities:")
print(", ".join(sorted(Visited_cities)))

# 5. Check if Paris is in the set
if "Paris" in Visited_cities:
    print("Paris is in the set")
else:
    print("Paris is not in the set")
