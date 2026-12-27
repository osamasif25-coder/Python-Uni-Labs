# Original list
original_list = [30, 1, 2, 1, 0]

# Apply append() method
list1 = original_list.copy()
list1.append(40)
print("After append:", list1)

# Apply remove() method
list2 = original_list.copy()
list2.remove(1)
print("After remove:", list2)

# Apply pop(1) method
list3 = original_list.copy()
list3.pop(1)
print("After pop(1):", list3)

# Apply pop() method
list4 = original_list.copy()
list4.pop()
print("After pop():", list4)

# Apply sort() method
list5 = original_list.copy()
list5.sort()
print("After sort:", list5)

# Apply reverse() method
list6 = original_list.copy()
list6.reverse()
print("After reverse:", list6)