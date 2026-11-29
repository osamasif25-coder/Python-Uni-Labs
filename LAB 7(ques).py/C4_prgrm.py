# Defining a function with a default country
def describe_city(city, country="America"):
    # Displaying the city along with its country
    print(city + " is in " + country + ".")

# Calling the function with the default country
describe_city("Los Angelos")

# Passing another city with the default country
describe_city("Dallas")

# Providing a different country as an argument
describe_city("Munich", "Germany")