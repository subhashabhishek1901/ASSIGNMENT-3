# TASK-1
n=int(input("Enter a number which you want factorial :"))
def factorial(n):
    if n<2:
        return 1
    else:
        return n*factorial(n-1)
    fact=factorial(n)
    print("The factorial of",n,"is",fact)





# TASK-2
import math
n=int(input(" 1. squareroot of the number\n 2. natural logarithm (log base e) of the number\n 3. sine of the number (in radians)"))
p=int(input("Enter a number :"))
if n==1:
    square_root=math.sqrt(p)
    print("The square root is :",square_root)
elif n==2:
    log=math.log(p)
    print("the natural logarithm is :",log)
elif n==3:
    sin=math.sin(p)
    print("the sine of the number is :",sin)
else:
    print("enter the valid choice")