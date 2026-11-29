# Creating a function to compare three numbers
def max(a, b, c):
    # Checking if the first number is greatest
    if a > b and a > c:
        return a
    # Comparing the second number with the others
    elif b > a and b > c:
        return b
    # Returning the third number if it is largest
    else:
        return c

# Calling the function with three integer values
result = max(10, 31, 20)

# Printing the highest number
print("Maximum number is:", result)