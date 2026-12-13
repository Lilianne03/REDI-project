inventory = {
    "apple": 5,
    "banana": 3,
    "orange": 2,
    "pear": 1
}

while True:
    item = input("Please enter an item you want to buy or exit: ")
    if item == "exit":
        break

    if item in inventory and inventory[item] > 0:
        inventory[item] -= 1
        print(inventory[item])
    else:
        print(f"Sorry there are no {item} left.")
    if item not in inventory:
        print("Sorry item not available.")
    

    # for item in inventory:
    #     if item == inventory[item]:
    #         inventory[item] - 1
    #         print(inventory)