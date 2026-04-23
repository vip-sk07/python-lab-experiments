import math 

def check_num(n):
    if n>0:
        if n%2==0:
            print("even number")
        else:
            print("odd number")
    elif n<0:
        print("it is negative number")
    else:
        print("number is zero")
        
def factorial_num(a,b,c):
    s=min(a,b,c)
    print("factorial of %d is %d"%(s,math.factorial(s)))
    
def is_armstrong(num):
    temp = num
    power = 0
    while temp > 0:
        temp=temp//10
        power =power+1
    temp = num
    total = 0
    while temp > 0:
        digit = temp 
        total =total+ digit ** power
        temp=temp//10
    return total==num

def is_prime(num):
    if num<=1:
        return 0
    for i in range(2,num):
        if num%i==0:
            return 0
    return 1
    
def fib_num():
    n=int(input("enter the limit:"))
    a=-1
    b=1
    print("fibonacci number")
    for i in range(n):
        c=a+b
        print(c)
        a=b
        b=c
    print("\n")
           
n=int(input("enter the number:"))
check_num(n)
print("enter a three numbers to check biggest number\n")
a=int(input("enter a:"))
b=int(input("enter b:"))
c=int(input("enter c:"))
factorial_num(a,b,c)
num=int(input("enter the number to check armstrong number or not:"))
if num==is_armstrong(num):
    print("the given number is %d is armstrong",num)
else:
    print("the given number is %d not armstrong number",num)
if num==is_prime(num):
    print("the given number is %d prime number",num)
else:
    print("the given number is %d not prime number",num)     
fib_num()