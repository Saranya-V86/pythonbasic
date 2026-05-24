from functools import reduce

# add_lambda=lambda x,y:x+y
# print(add_lambda(2,3))

# # Map,Filter,Reduc
# numbers=[1,2,3,4]
# squared=list(map(lambda x:x**2,numbers))
# print(squared)

# # Filter
# even_numbers=list(filter(lambda x:x%2==0,numbers))
# print(even_numbers)

# #Reduce
# product=reduce(lambda x,y:x*y,numbers)
# print(product)

# Write a Python program to sort tuples using Lambda.
t1=(2,8,4,7)
t1=list(t1)
t2=sorted(t1,key=lambda b:b) 
print(t2)
t2=tuple(t2)
print(t2)

# Write a Python program to square and cube every number in a given list of integers using Lambda
list_num=[2,3,4,5,6]
squared=list(map(lambda x:x**2,list_num))
print(squared)

cube=list(map(lambda x:x**3,list_num))
print(cube)
# Write a Python program to count the even and odd numbers in a given list of integers using Lambda.
even_numbers=list(filter(lambda x:x%2==0,list_num))
print(even_numbers)
odd_numbers=list(filter(lambda y:y%2!=0,list_num))
print(odd_numbers)

# Write a Python program to add two given lists using map and lambda.
list1=[2,3,4,5]
list2=[6,7,8,9]
result=(list(map(lambda x,y:x+y,list1,list2)))
print(result)

