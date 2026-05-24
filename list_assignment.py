# Exercise 1: Perform Basic List Operations
# Exercise 2: Perform List Manipulation
# Exercise 3: Sum and average of all numbers in a list
# Exercise 4: Reverse a list
# Exercise 5: Turn every item of a list into its square
# Exercise 6: Find Maximum and Minimum
# Exercise 7: Count Occurrences
# Exercise 8: Sort a list of numbers
# Exercise 9: Create a copy of a list
# Exercise 10: Combine two lists

# Ex1clue:Perform following operations on given list
# Access Elements: Print the third element.
# List Length: Print the number of elements in the list
# Check if Empty: Write a code to check is list empty

# Ex2clue: Perform following list manipulation operations on given list
# Change Element: Change the second element of a list to 200 and print the updated list.
# Append Element: Add 600 o the end of a list and print the new list.
# Insert Element: Insert 300 at the third position (index 2) of a list and print the result.
# Remove Element (by value): Remove 600 from the list and print the list.
# Remove Element (by index): Remove the element at index 0 from the list print the list.

# Exercise 1: Perform Basic List Operations
Li=[11,23,2,4,63]

print(Li[2])
print(len(Li))

if len(Li)==0:
    print("List is empty")
else:
    print("List is not empty")

# # Exercise 2: Perform List Manipulation
Li=[11,23,2,4,63]
# #change
Li[2]=200
print(Li[2])
# #append
Li.append(600)
print(Li)

# #insert
Li.insert(2,300)
print(Li)

# #remove
Li.remove(600)
print(Li)

# # remove the value using index
Li.pop(3)
print(Li)

# Exercise 3: Sum and average of all numbers in a list
li=[30,40.5,60,50,66]
print(sum(li))

print(sum(li)/len(li))

# Exercise 4: Reverse a list
# li.reverse() - the index number changes
# print(li)
#print(li[::-1]) - the index number will be same even after reversing

# Exercise 5: Turn every item of a list into its square
li=[2,3,4,5,6]
squares=[x**2 for x in li]
print(squares)

# # Exercise 6: Find Maximum and Minimum
li=[2,3,4,5,6]
print(max(li))
print(min(li))

# # Exercise 7: Count Occurrences
l2=[1,2,3,3,3,3,3,3,4,5,6]
print(l2.count(3))

# #sort a list of number
l3=[3,5,6,8,2,1]
l3.sort()
print(l3)

#create a copy of list
a=[3,5,6,8,2,1]
b=a
print(b)

#combine two list
l1=[1,3,4,5,6]
l2=[4,6,7,8,9]
add_lst=l1+l2
print(add_lst)