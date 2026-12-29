cities = ["Hyderabad", "Chennai", "Mumbai", "Delhi", "Bangalore"]

city = "Mumbai"

if city in cities:
    cities.remove(city)
    print(city, "removed successfully")
else:
    print(city, "not found in the list")

print("Updated city list:", cities)