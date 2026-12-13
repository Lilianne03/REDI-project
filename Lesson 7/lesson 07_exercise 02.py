#While Loop and Average Calculation Keep asking the user to enter numbers until they enter a negative number. 
#Calculate and print the average of all numbers entered before the negative number.

number = int()

sum = 0
count = 0
while number >= 0:
    number = int(input("Please enter a number: "))
    count += 1
    sum += number
    if number <= 0:
        break
    average = (f"{sum/ count:.1f}")
print (average)
    