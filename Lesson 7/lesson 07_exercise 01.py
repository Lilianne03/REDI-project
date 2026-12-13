beverage = ""

while beverage != "exit":
    beverage = input("Would you like to have coffee or tea? ").lower()
    if beverage == "tea":
        print ("Your tea is being prepared.")
    elif beverage == "coffee":
        print("Your coffee is being prepared.")
    elif beverage != "exit":
        print("Beverage not avaialable")



