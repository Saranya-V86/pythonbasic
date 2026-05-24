#if-else
# a=25

# if a>5:
#     print("A is greater than 5")
# else:
#     print("A is less than 5")

# age=20

# if age>=18:
#     print("You are eligible for voting")
# else:
#         print("You are not eligible for voting")
    

# age=30

# if age>=21:
#        print("You are eligible for participating in election")
# else:
#         print("You are not eligible for participating in election")

#elif 
# age=int(input("Enter the age: ")) # this will convert string to int

# if age>=21:
#     print("You are eligible for both")
# elif age>=18 and age<=21:
#     print("Eligible for voting only")
# else:
#     print("Not eligible for both")

# - WAP to find greatest of 3 numbers a=10,b=27,c=6.
# - WAP to check whether 10 is divisible in both 2 and 4.
# - WAP to check whether 8 is divisible in either 3 or 4.

# a=10
# b=27
# c=6
# if(a>b):
#     print("A is greater")
# elif (b>c):
#     print("B is greater")
# elif (c>a):
#     print("C is greater")

# if(a>b) and (a>c):
#     print("A is greater")
# elif(b>a) and (b>c):
#     print("B is greater")
# else:
#     print("C is greater")    

# And operator
# div=10
# if div%2==0 and div%4==0:
#     print("the number is divisible by both")
# elif div%2==0:
#     print("the number is divisible by 2")
# elif div%4==0:
#     print("the number is divisible by 4")
# else:
#     print("the number not divisible by 2 and 4")

# OR operator
# div=20
# if div%3==0 or div%4==0:
#     print("the number is divisible by either 3 or 4")
# elif div%3==0:
#     print("the number is divisible by 3")
# elif div%4==0:
#     print("the number is divisible by 4")
# else:
#     print("the number is not divisible by both")

# WAP to print Grades:
# Grade A: if marks is beteween 76 and 100
# Grade B: if marks is beteween  51 and 75
# Grade C: if marks is beteween 26 and 50
# Grade D: if marks is beteween 0 and 25
# Write a Python program to check if a number is positive, negative, or zero.
# Write a Python code to check if a number is even or odd
# Write a Python program to find the maximum of three numbers

# Write a Python program to check if a number is positive, negative, or zero.

# marks=int(input("Enter the number:"))

# if marks>=76 and marks<=100:
#     print("A grade")
# elif marks>=75 and marks<=51:
#     print("B grade")
# elif marks>=50 and marks<=26:
#     print("C grade")
# elif marks<=25 and marks<=0:
#     print("D grade")
# else:
#     print("No grade")

#even or odd

# num=int(input("Enter the number:"))

# if(num%2!=0):
#     print("the number is even")
# else:
#     print("the number is odd")


# #max of three numbers
# num=int(input("Enter the number:"))
# num1=int(input("Enter the number:"))
# num2=int(input("Enter the number:"))


# if(num>num1) and (num>num2):
#     print("largest is : " ,num)
# elif(num1>num2) and (num1>num):
#     print("the largerst is: " ,num1)
# else:
#     print("the largest number is: ",num2)

#postive negative 0
num=int(input("Enter the number:"))

if num>0:
    print("the number is positive")
elif num<0:
    print('the number is negative')
else:
    print("the number is zero")

