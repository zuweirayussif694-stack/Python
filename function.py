#normal function

def add (a,b,c,d):
    return a+b+c+d
print(add(15,20,25,30))

def multiply (a,b,c):
    return a*b*c
print(multiply(9,14,7))

def subtract (x,y,z):
    return x-y-z
print(subtract(32,9,23))

def divide (x,y):
    return x/y
print(divide(37,4))

def arithmetic (a,b,x,y,Z):
    return ((a+b)*(x-y))/Z
print(arithmetic(47,33,18,15,12))



num = float(input("Enter first number:  "))
operation = ("Enter opt(+,-,*,/): ")
num2 = float(input("Enter second number: "))
print(2*2)


def add (a,b):
    return a+b
print(add(2,3))

def subtract (c,d):
    return c-d
print(subtract(5,4)) 

def multiply (e,f):
    return e*f
print(multiply(10,2))

def divide (g,h):
    return g/h
print(divide(20,5))

#defult function
def add(a,b=5):
    return a+b
print(add(5,5))

def subtract(b,a=5):
    return a-b
print(subtract(10,5))

def multiply(x,y=5):
    return x*y
print(divide(15,5))

def add(a,b=5):
    return a+b
print(add(5,5))


#lambda function
def greet():
   return "hello"
#print(greet())

greet = lambda :"hello"
#print(greet())

def add (a,b,):
    return a + b
print (add(5,5))   
    
