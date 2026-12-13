#1
city = ""
while True:
    city = input("Enter the name of your city: ")
    if city == "exit":
        break
    temperature = float(input(f"What is the temperature in degree Farenheit in {city}? "))
    temperature_c = float((temperature - 32)*(5/9))
    print(f"The current temperature in {city} is {temperature_c: .1f} degrees Celcius or {temperature} degrees Farenheit.")
    if temperature_c < 0:
        print("Alert! The temperature is below freezing point.")
    elif temperature_c == 0:
        print("The temperature is at freezing point")
    else:
        print("The temperature is above freezing point.")

#2
city = ""
while True:
    city = input("Enter the name of a city: ")
    if city == "exit":
        break
    temp = float(input(f"What is the temperature in degree Farenheit in {city}? "))
    temp_c = (temp - 32)*(5/9)
    temp_c = float((temp - 32)*(5/9))
    print(f"The current temperature in {city} is {temp_c: .1f} degrees Celcius or {temp} degrees Farenheit.")
    if temp_c < 0:
        print("Alert! The temperature is below freezing point.")
    elif temp_c == 0:
        print("The temperature is at freezing point")
    else:
        print("The temperature is above freezing point.")
maximum = max (temp_c)
minimum = min (temp_c)
print(f"The highest temperatur is {maximum} and the lowest temperature is {minimum}.")