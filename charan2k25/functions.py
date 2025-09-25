##FUNCTIONS
#Syntax
def greet():
    print("welcome to python functions!")
greet()

#passing parameters and arguments
#example
def greet_user(name):
    print("hello,",name)
#calling function with argument
greet_user("hero") 

##function arguments types
#a.positional arguments
def add(a,b):
    print("sum is:",a+b)
add(5,10)

#key arguments(specify arguments by parameter name)
def introduce(name,age):
    print(f"my name is {name} and i am {age} years old")
introduce(age=29,name="hero")

#b.default arguments
def greet(name="guest"):
    print("hello,",name)
greet()
greet ("ram")