# Create a list of guests
guests = ["Ali", "Ahmed", "Usman", "Hamza"]

# Print invitations to all guests
print("First Set of Invitations:")

for guest in guests:
    print("Dear", guest, ", you are invited to dinner.")

# Remove a guest who cannot attend
# Ahmed is at index 1
del guests[1]

# Add a new guest at the same index
guests.insert(1, "Bilal")

# Send invitations again
print("\nNew Set of Invitations:")

for guest in guests:
    print("Dear", guest, ", you are invited to dinner.")