# Creating a function to check the given range
# Checking whether the number falls between 3 and 8
# Printing a message when the number is within range
# Displaying a message for values outside the range
# Testing the function with three different numbers
def test_range(n):
    if n in range(3,9):
        print(n, "is in the range")
    else:
        print("The number is outside the given range.")

test_range(7)
test_range(10)
test_range(4)