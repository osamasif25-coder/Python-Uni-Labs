# Using floor division instead of modulus
# This condition does not correctly identify even numbers
def type_of_int(i):
    if i // 2 == 0:
        return 'even'
    else:
        return 'odd'