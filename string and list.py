F_Name="Saranya"
L_Name="Vageesh"
age=36

print(F_Name + L_Name)
print(F_Name[3])
print(F_Name[1:4]) #slicing
print(F_Name + str(age))
print(f"My name is {F_Name} {L_Name} and age is {age}") # string formatting

for i in F_Name:
     print(i, end="")
     print(end=" ")
text="hello codemy"
print(text.upper())

print(text.replace("codemy", "Uncodemy"))

### LIST
li=[12,12.5,"Tree",False,33]
#   0   1     2     3    4
#            0123
print(li[1])
print(li[2][3])
print(li[3])

#slicing:
number=[1,2,3,4,5]
print(number[1:4])

#List comprehension
squares=[x**2 for x in range(5)]
print(squares)

#sorting and reversing
numbers=[]