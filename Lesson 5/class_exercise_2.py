# Use this dictionary:
# luggage = {
#     'bag': ['smartphone', 'chewing gum', 'wallet'],
#     'backpack': ['laptop', 'notepad', 'sandwich', 'energy drink']
# }
# Add a key called pocket, and set its value to integer 50
# Sort the items in the backpack key
# Remove sandwich from the list of items under the backpack key
# Add 10 to the number stored under the key pocket

luggage = {"bag": ["smartphone", "chewing gum", "wallet"],
           "backpack": ["laptop", "notepad", "sandwich", "energy drink"]}
luggage["pocket"] = 50 #or int(50)
print(luggage)
# backpack = ["laptop", "notepad", "sandwich", "energy drink"]
# backpack.sort()
# print(backpack)

backpack = luggage["backpack"]
backpack.sort()
print(luggage)

backpack.remove("sandwich")
print(luggage)

luggage["pocket"] += 10
pocket = luggage["pocket"]

print(luggage)

luggage["pocket"] = [50, 10]
pocket = luggage["pocket"]

print(luggage)