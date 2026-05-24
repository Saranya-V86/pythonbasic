# def m():
#     print("Saranya")
#     print("Female")
#     print("37")
#     print("Bangalore")
# m()

# # Ex: WAP to define a function to calculate addition, subtraction, multiplication, division, remainder, exponential of two numbers

# def diff_Operations(a,b):
#     print(a+b)
#     print(a-b)
#     print(a*b)
#     print(a/b)
#     print(a%b)
#     print(a**b)
# diff_Operations(8,3)
    
# WAP to define a function for sum, difference, multiplication and division
def sum(a,b):
    print("The sum is :" ,a+b)
def diff(a,b):
    print("the difference is: ",a-b)
def mul(a,b):
    print("the multiplication is: ",a*b)
def div(a,b):
    print("the division is : ",a/b)

sum(10,20)
diff(30,45)
mul(4,5)
div(55,11)
# WAP to print the even number from a range by defining functions

def show_evens(start, end):
    for i in range(start, end+1):
        if i % 2 == 0:
         print(i)
# 2. Call the function
show_evens(1, 10)

# 1. Write a Python function to find the maximum of three numbers.
def find_max(a, b, c):
    print("The maximum value is: ",max(a,b,c))
find_max(10,34,54) 

# 2. Write a Python function to sum all the numbers in a list.

def sum_list(numbers):
    total = 0  
    for x in numbers:
        total = total + x  
    print(total)    
sum_list([8, 2, 3, 0, 7])

# 3. Write a Python function to multiply all the numbers in a list.
def mul_list(numbers):
    mul=1
    for x in numbers:
        mul=mul*x
    print(mul)
mul_list([2,3,4,5])    

# 4. Write a Python function to calculate the factorial of a number (a non-negative integer). The function accepts the number
#  as an argument.

def calculate_factorial(n):
    result = 1
    
    for i in range(1, n + 1):
        result = result * i
    
    print("The factorial of", n, "is", result)

calculate_factorial(5)


# 5. Write a Python program to print the even numbers from a given list.
def print_evens(numbers):
    for x in numbers:
        
        if x % 2 == 0:
            print(x)

print_evens([8, 2, 3, 0, 7])

