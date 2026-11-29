# Defining a function to calculate GCD
def find_gcd(a, b):
    # Repeating until the second number becomes zero
    while b:
        # Updating both values using remainder
        a, b = b, a % b

    # Returning the final GCD
    return a

# Assigning values to the variables
num1 = 50
num2 = 30

# Finding the GCD of both numbers
result = find_gcd(num1, num2)

# Displaying the calculated GCD
print("GCD is:", result)