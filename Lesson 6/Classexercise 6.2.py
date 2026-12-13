
# math library
import math
x = 16
print(math.sqrt(x))
pi = 3.1415
print(math.sin(pi))


# random library
import random
random_nbrs = []
for i in range(10):
    random_nbrs.append(random.randint(1, 100))
    print(random_nbrs)


# requests library
import requests
city_name = input("Please enter the city")
api_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city_name}&count=1&language=en&format=json"

# The response from the API
api_response = requests.get(url = api_url) # the function we use from requests

# Converts the response from the API to the dictionary
api_response_json = api_response.json() # 

# Parse the response to get the required information
#print(f'The response from the API: {api_response_json}')

all_results = api_response_json["results"]
#print(f'All the results: {all_results}')

city_result = all_results[0]
print(f'The first result: {city_result}')

city_population = city_result["population"]
city_name = city_result["name"]

print(f'The population of {city_name}: {city_population}')

print(f'The latitude in {city_name}: {city_result["latitude"]}')
print(f'The longitude in {city_name}: {city_result["longitude"]}')
print(f'The elevation in {city_name}: {city_result["elevation"]}')