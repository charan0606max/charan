#example(1) handling zero division error
try:
    x=10/0
except ZeroDivisionError:
    print("cannot divide by zero")
finally:
    print(" program ended")

#ex 2 multiple exceptions
try:
    num=int("abc")
    result=10/0
except ValueError:
    print("x invalid number")
except ZeroDivisionError:
    print("cannot divide by zero")
finally:
    print("done")

#ex 3 catch any exception
try:
    f=open("data.txt")
except Exception as e:
    print("error:",e)
finally:
    print("file handling attempted")