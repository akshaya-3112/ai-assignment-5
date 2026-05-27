places = {
    "beach": ["Baga Beach", "Calangute", "Anjuna Beach"],
    "history": ["Fort Aguada", "Chapora Fort"],
    "nature": ["Dudhsagar Falls", "Spice Plantation"]
}

hotels = {
    "low": "Budget Inn",
    "medium": "Sea View Resort",
    "high": "Taj Resort"
}

food = {
    "veg": ["Veg Thali", "Paneer Curry"],
    "nonveg": ["Fish Curry", "Chicken Xacuti"]
}

interest = input("Enter interest: ")
budget = input("Enter budget level (low/medium/high): ")
food_pref = input("Food preference (veg/nonveg): ")

print("\nRecommended Places:")

for place in places.get(interest, []):
    print(place)

print("\nSuggested Hotel:")
print(hotels.get(budget))

print("\nFood Recommendations:")

for item in food.get(food_pref, []):
    print(item)
