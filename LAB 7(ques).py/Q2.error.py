# Creating a function to display pet information
# Setting cat as the default animal type
# Printing the animal category
# Displaying the pet's name
def describe_pet(pet_name, animal_type='Cat'):
    print("\nI have a ", animal_type, ".")
    print("My ", animal_type + "'s name is ", pet_name + ".")

# Calling the function with a pet name
describe_pet("Kitty")