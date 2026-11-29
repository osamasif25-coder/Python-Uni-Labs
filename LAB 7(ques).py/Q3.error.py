# Defining a function to check an integer
# Using modulus to check whether the remainder is zero
# Returning even for divisible numbers
# Returning odd for the remaining numbers
def type_of_int(i):
    if i % 2 == 0:
        return 'even'
    else:
        return 'odd'

# Calling the function and displaying the results
print(type_of_int(4))
print(type_of_int(7))