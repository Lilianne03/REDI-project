# Create a function that greets a list of persons.
# The function should take two arguments names_list and greeting_text. 
# Inside the function create a for-loop which iterates over 
# the names and prints out the greeting of your choice

# names_list = ["Maria", "Olabisi", "Ronah", "Olubukola"]
# greeting_text = "Hello, "

# Function to greet a list of people:
def greet_people(names_list, greeting_text):
  for name in names_list:
    print(f"{greeting_text}{name}")

greet_people(["Maria", "Olabisi", "Ronah", "Olubukola"], "Hello, ")
greet_people(["Maria", "Olabisi", "Ronah", "Olubukola"], "Good morning, ")
greet_people(["Maria", "Olabisi", "Ronah", "Olubukola"], "Good day, ")


# Function to greet people based on familiarity
def greet_people_special(names_list, greeting_text_standard, greeting_text_casual, greeting_text_formal):
  for name in names_list:
    if (name == "Maria"):
      print(f"{greeting_text_casual}{name}")
    elif (name == "Olabisi"):
      print(f"{greeting_text_formal}{name}")
    else:
      print(f"{greeting_text_standard}{name}")

greet_people_special(["Elissavet", "Noorina", "Chinonso", "Queensly"], "Hello ", "Wassup, ", "Good day to you, miss ")

# Area Calculator: Define functions for calculating the area of a circle, square,
# and triangle. Prompt the user to choose a shape and input the necessary parameters 
# to calculate and display the area.
# The area of a circle is calculated as follows: area = pi * radius * radius
# The area of a square is calculated as follows: area = length * length
# The area of a triangle is calculated as follows: area = 0.5 * base * height


def calculate_area_circle_formula(radius):
    return 3.14 * radius * radius

# This function calculates the circle area
def calculate_area_circle():
  radius = float(input("What's the circle radius?"))
  area = calculate_area_circle_formula(radius)
  return area

def calculate_area_square():
  length = float(input("What's the length of the square side?"))
  area = length * length
  return area

def calculate_area_triangle():
  base = float(input("What's the triangle base?"))
  height = float(input("What's the triangle height?"))
  area = 0.5 * base * height
  return area

def calculate_area(shape):
  if (shape == "circle"):
    return calculate_area_circle()
  elif (shape == "square"):
    return calculate_area_square()
  elif (shape == "triangle"):
    return calculate_area_triangle()
  else: 
    print("I need a proper shape!")
    return None

shape_choice = input("Which shape are you calculating the area for? (circle/square/triangle)")
print(calculate_area(shape_choice))

def my_func(list):
  list.append("Ronah")
  list.remove("Olabisi")

first_list = ["Maria", "Olabisi", "Ronah", "Olubukola"]
print(first_list)
my_func(first_list)
print(first_list)

second_list = ["Elissavet", "Noorina", "Chinonso", "Queensly"]
my_func(second_list)
print(second_list)