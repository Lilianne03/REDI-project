#1
words = ["house", "car ", "bicycle", "umbrella", "computer"]
for word in words:
    print(f"The word {word} has {len(word)} letters.") 

#2
fav_fruits = ["Tangerine", "Kiwi", "Bananas", "Papaya", "Star apple", "Pear", "Strawberry"]
print(fav_fruits[2])
fav_fruits.append("Mango")
fav_fruits.append("Pineapple")
print(fav_fruits)
fav_fruits.pop(1)
print(fav_fruits)

#3
fav_colours = []
for c in range(5):
    colour = input("Enter your favourite colour: ")
    fav_colours.append(colour)
print(f"Your favourite colours are: {", ".join (fav_colours)}.")

#4
numbers = list(range(1,21))
even_numbers = []
for number in numbers:
    if (number % 2 == 0):
        even_numbers.append(number)
print(f"The even numbers between 1 and 20 are: {even_numbers}.")      
    
#5
numbers = [12, 3, 5, 19, 7, 3, 1, 5]
largest = numbers[0]
smallest = numbers[0]
for number in numbers:
    if number > largest:
        largest = number
    if number < smallest:
        smallest = number
print (f"The largest number is: {largest}.")
print (f"The smallest number is: {smallest}.")

