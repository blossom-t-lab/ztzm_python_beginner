Visited_cities = {
    'Tokyo', 'London', 'New York', 'Berlin', 'Paris',
}
Visited_cities.add('Tokyo')
Visited_cities.add('Berlin')
Visited_cities.discard('Sydney')
print("Cities visited:")
print("\n".join(['Tokyo', 'London', 'New York', 'Berlin', 'Paris']))

if 'Paris' in Visited_cities:
    print("You've been to Paris!")
else:
    print("Will go one day")
