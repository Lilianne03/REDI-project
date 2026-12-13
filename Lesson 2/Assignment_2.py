# 1
city = input("Enter the name of your city: ")
temperature = float(input(f"What is the temperature in degree Farenheit in {city}? "))
temperature_c = float((temperature - 32)*(5/9))
if temperature_c < 0:
 print(f"Alert! The temperature is {temperature_c: .1f} degrees celcius. It is below freezing point.")
elif temperature_c == 0:
 print("The temperature is at freezing point")
else:
 print(f"The temperature is {temperature_c: .1f} degrees celcius. It is above freezing point.")

# 2
city_1 = input("Enter the name of your current city: ")
city_2 = input("Enter the name of another city you visited recently: ")
temperature_1 = float(input(f"Enter the current temperature in {city_1} in degree Farenheit: "))
temperature_2 = float(input(f"Enter the current temperature in {city_2} in degree Farenheit: "))
temperature_1c = float((temperature_1 - 32)*(5/9))
print(f"The temperature in {city_1} is {temperature_1c: .1f} degrees celcius")
temperature_2c = float((temperature_2 - 32)*(5/9))
print(f"The temperature in {city_2} is {temperature_2c: .1f} degrees celcius")
if temperature_1c < 0 and temperature_2c < 0:
 print("Alert: The temperatures in both cities are below freezing point.")
elif temperature_1c < 0 or temperature_2c < 0:
 print("Alert: The temperature in one of the cities is below freezing point.")
else:
 print("The temperatures in both cities are above the freezing point.")

# 3
grade = input("Enter a number between 0 and 100: ")
grade_s = int(grade)
if grade_s >= 90:
 print("Final grade: A")
elif grade_s >= 80 and grade_s <=89:
 print("Final grade: B")
elif grade_s >= 70 and grade_s <= 79:
 print("Final grade: C")
elif grade_s >= 60 and grade_s <= 69:
 print("Final grade: D")
else:
 print("Final grade: F")

# 4
age = int(input("Please enter your age: "))
if age >= 0 and age <= 3:
 print("Ticket price: Free")
elif age >= 4 and age <= 12:
 print("Ticket price: €10")
elif age >= 13 and age <= 64:
 print("Ticket price: €15")
else: 
 print("Ticket price: €5")

# 5
x = int(input("Enter an integer: "))
if x >= 10 and x <= 50:
 print("The number is from 10 to 50.")
elif x < 0:
 print("The number is less than 0.")
else:
 print("The number is invalid.")

# 6
beverage = input("What beverage would you like to have? ")
if beverage == "tea":
 print("Preparing tea...")
elif beverage == "coffee":
 print("Preparing coffee...")
else:
 print("Your selected beverage is currently not available.")