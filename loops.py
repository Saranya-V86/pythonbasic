# for i in range(5):
#     if i<4:
#         print(i,end=",")    #end="" - no space  end=" " - space then o/p will with space
#     else:
#         print(i)


#WAP to print from 1 to 25 using for loop
#WAP to print from -25 to -5 using for loop

# for i in range(1,25):
#     print(i,end=" ")
# print("")

# for i in range(-25,-5):
#     print(i,end=" ")

# Exercise 1: Print first 10 natural numbers using for loop
# Exercise 2: Calculate sum of all numbers from 1 to a given number
# Exercise 3: Print multiplication table of a given number
# Exercise 4: Display numbers from a string using a loop
# Exercise 5: Count the total number of digits in a number

# Exercise 1: Print first 10 natural numbers using for loop
# for i in range(1,11):
#         if i<10:
#             print(i,end=",")
#         else:
#               print(i)

# Exercise 2: Calculate sum of all numbers from 1 to a given number
# num=int(input("Enter the number: "))
# sum=0
# for i in range (num+1): 
#     sum=sum+i
# print(sum)

# Exercise 3: Print multiplication table of a given number
# num=int(input("Enter the number:"))
# for i in range(1,11):
#     mul=i*num
#     print(mul)
    

# Exercise 4: Display numbers from a string using a loop
# a="12345678"
# for i in a:
#     print(int(i))

# Exercise 5: Count the total number of digits in a number
# a=12345678

# for i in str(a):
#     print(type(i),i)

# a=18787499
# count=0
# for i in str(a):
#     count+=1
# print(count)

#using length method
# a=65478568

# b=str(a)
# print(len(b))

#While loop
# a=0
# while a<5:
#     print(a)
#     a+=1

# Exercise 1: Print first 10 natural numbers using while loop
# Exercise 2: Calculate sum of all numbers from 1 to a given number
# Exercise 3: Print multiplication table of a given number
# Exercise 4: Display numbers from a string using a loop
# Exercise 5: Count the total number of digits in a number

#ex1
# a=1
# while a<11:
#     print(a)
#     a+=1

#ex2
# num=int(input("Enter the number: "))
# a=0
# sum=0
# while a<num+1:
#     sum=sum+a
#     a+=1
# print(sum)

#ex3: Multiplication
# num=int(input("Enter the number:"))
# a=1
# while a<11:
#     print(a*num)
#     a+=1

#ex:4
# a="1276363"
# i=0
# while i<len(a):
#     print(a[i])
#     i+=1

#ex5:
# a=1324354
# count=0
# while a!=0:
#     a=a//10
#     count+=1
# print(count)    

# Display numbers from -10 to -1 using for loop
# Display a message “Done” after the successful execution of the for loop

# for i in range(-10,0):
#     print(i,end=" ")
# print("done")    