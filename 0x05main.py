Visited_cities = {
    'England', 'Uganda', 'south africa', 'Japan','luxembourge', 'Mexico', 'Namibia', 'Germany', 'France',
}

Visited_cities.add('France')
print(f"Appended: {Visited_cities}")
Visited_cities.remove('Germany')
print(f"Removed: {Visited_cities}")
print('Namibia' in Visited_cities)
print("Visited Cities:", Visited_cities["city"])
