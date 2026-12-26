Visited_cities = {
    "New York", "London", "Tokyo", "Paris", "Sydney",
}

Visited_cities.add('Jamaica')
Visited_cities.add('Atlanta')
Visited_cities.discard('Sydney')
print("Cities visited:")
print(", ".join(sorted(Visited_cities)))
if 'Paris' in Visited_cities:
    print("You've been to paris!")
else:
    print("Will go oneday")
