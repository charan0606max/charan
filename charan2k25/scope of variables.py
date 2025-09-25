#scope of variables
#local variable(access only inside the function)
#global variable(access outside all functions)
x=100
def func():
    y=50
    print("inside function,x=",x)
    print("inside function,y=",y)
func()
print("outside function,x=",x)

##problems
##1.multiplication of numbers
n1=int(input("enter first number"))
n2=int(input("enter secomd number"))
def mul_numbers(a,b):
    return a*b
result=mul_numbers(n1,n2)
print(result)

##2.check if the number even or odd
def check_even_odd(num):
    if num%2==0:
        print(f"{num} is even")
    else:
        print(f"{num} is odd")
check_even_odd()

##3.factorial of n
n1=int(input("enter number"))
def factorial(n):
    result=1
    for i in range (1,n+1):
        result *=i
    return result
print(factorial(n1))

##4.function largest_of_three(a,b,c)
n1=int(input("enter first number"))
n2=int(input("enter second number"))
n3=int(input("enter third number"))
def largest_of_three(a,b,c):
    if a>=b and a>=c:
        return a
    elif b>=a and b>=c:
        return b
    else:
        return c
print(largest_of_three(n1,n2,n3))

##5.reverse strings
str=input("enter string")
def reverse_strings(s):
     return s[::-1]
print(reverse_strings(str))

##6.the number of vowels
def count_vowels(word):
    vowels="aeiouAEIOU"
    count=0
    for char in word:
        if char in vowels:
            count+=1
    return count
print (count_vowels("programming"))