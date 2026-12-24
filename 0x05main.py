Visited_cities = {
    "city":['England', 'Uganda', 'south africa', 'Japan','luxembourge', 'Mexico', 'Namibia', 'Germany', 'France',]
}


Visited_cities["city"].append("Mexico")
print("After adding a duplicate city:", Visited_cities["city"])
Visited_cities['city'].remove("south africa")
print("After removing an existing city:", Visited_cities["city"])
print("Visited Cities:", Visited_cities["city"])
