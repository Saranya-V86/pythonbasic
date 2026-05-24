# Exercise 1: Perform Basic Tuple Operations
t1=(1,2,3,4,5)
print(t1[2]) #third element
print(len(t1))
# Exercise 2: Tuple Repetition
t2=(1,2,3,4,5)
print(t2*3)
# Exercise 3: Slicing Tuples
print(t2[1:4])
# Exercise 4: Reverse the tuple
print(t2[::-1])
# Exercise 5: Access Nested Tuples
t3=(1,2,3,4,5,(True,"apple",2,3,4.5))
print(t3)
# Exercise 6: Create a tuple with single item 50
single_tuple=(50,)
print(single_tuple)
print(type(single_tuple))
# Exercise 7: Unpack the tuple into 4 variables
t4=(1,2,3,4)
a,b,c,d=t4
print(a)
print(b)
print(c)
print(d)
# Exercise 8: Swap two tuples in Python
t1=(1,2,3,4)
t2=(5,6,7,8)
t1,t2=t2,t1
print(t1)
print(t2)
# Exercise 9: Copy Specific Elements From Tuple
t3=t1
print(t3)
# Exercise 10: List to Tuple
l1=[3,4.5,True,"apple"]
t1=tuple(l1)
print(t1)






