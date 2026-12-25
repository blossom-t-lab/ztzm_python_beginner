Visited_cities = {
    "New York", "London", "Tokyo", "Paris", "Sydney",
}

Visited_cities.add('London')     # duplicate, nothing changes
Visited_cities.add('Jamaica')
Visited_cities.add('Atlanta')
Visited_cities.discard('Sydney')

print("Visited Cities:")         # change to the header your assignment wants
print(", ".join(sorted(Visited_cities)))

if 'Paris' in Visited_cities:
    print("I've been to Paris")
else:
    print("Will go one day")
