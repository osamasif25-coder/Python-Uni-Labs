# Defining the outer function
# Creating an inner function
# Assigning a new value to variable a
# Returning the sum of a and b
# Sending the inner function as a result
# Storing the returned function
# Calling the inner function with argument 4
def test(a):
    def add(b):
        a =+ 1
        return a+b
    return add

func = test(4)
print(func(4))