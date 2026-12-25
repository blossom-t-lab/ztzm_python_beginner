Visited_cities = {
    'England', 'Uganda', 'south africa', 'Japan','luxembourge', 'Mexico', 'Namibia', 'Germany', 'France',
}

Visited_cities.add('Jamaica')
Visited_cities.add('Atlanta')
Visited_cities.discard('Germany')
print(Visited_cities)
if 'Paris' in Visited_cities:
    print("I've been to paris")
else:
    print("Will go oneday")
