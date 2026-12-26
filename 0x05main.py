Visited_cities = {
     'Tokyo', 'London', 'New York', 'Berlin', 'Paris',
}

Visited_cities.add('Tokyo')
Visited_cities.add('Berlin')
Visited_cities.discard('Sydney')
print("Cities visited:")
print(", ".join(sorted(Visited_cities)))
if 'Paris' in Visited_cities:
    print("You've been to Paris!")
else:
    print("Will go oneday")
