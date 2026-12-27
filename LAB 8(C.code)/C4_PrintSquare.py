# Define a function without parameters
def printsquare():

    # Create an empty list to store square values
    squares = []

    # Take first 7 integer values
    for i in range(1, 8):

        # Calculate the square of each integer
        square = i ** 2

        # Store square value in the list
        squares.append(square)

    # Print the list of square values
    print("Square values:", squares)


# Call the function
printsquare()