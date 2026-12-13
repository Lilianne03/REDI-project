# Create a list of dictionary items, where each dictionary represents a book with
# keys like "title", "author", and "year". Print the details of all books.
# Example output:
# Title: The Hitchhiker's Guide to the Galaxy. By Douglas Adams. Published in 1979.
# Title: The Great Gatsby. By F. Scott Fitzgerald. Published in 1925.
# List of dictionaries:
# List_of_dicts = [{},{}]

# my_dict1 = {"title" : "Rich dad, poor dad", "author" : "Bay Hale", "year" : "1995"}
# my_dict2 = {"title" : "Before the sun sets", "author" : "Anne Hathaway", "year" : "2020"}

# # list_of_dicts = [{"title" : "Rich dad, poor dad", "author" : "Bay Hale", "year" : "1995"}, 
#                 #  {"title" : "Before the sun sets", "author" : "Anne Hathaway", "year" : "2020"}]

# title = my_dict1["title"]
# author = my_dict1["author"]
# year = my_dict1["year"]

# for key, value in my_dict1.items():
#     print(key, value)

# print (f"{title}, by {author}, published in {year}.")

list_of_dicts = [
    {"title" : "Rich dad, poor dad", "author" : "Bay Hale", "year" : "1995"}, 
    {"title" : "Before the sun sets", "author" : "Anne Hathaway", "year" : "2020"}
    ]
for item in list_of_dicts:
    print(f"{item["title"]} by {item["author"]} published in, {item["year"]}")