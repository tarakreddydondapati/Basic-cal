#def greet(name):
   # print("Hello")
  #  print(f"Welcome {name} to the application")
 #   print("Thank you for the visit")

#user = input("Enter your name:")
#greet(user)


#def multiply(a,b,c):
#    return a*b*c

#n1 = int(input("Number 1:"))
#n2 = int(input("Number 2:"))
#n3 = int(input("Number 3:"))

#print(n1+n2+n3)
from helpers import *

n1 = int(input("Enter the first number "))
n2 = int(input(" Enter the  Second  number "))

print("Select the operation to do the two number")
print("Type 1- Multiplication")
print("Type 2 - Addition")
print("Type 3 - subtraction")
print("Type 4 - Power / Exponential")
print("Type 5 - divide")


operator = int(input("Enter the Option from above"))

if operator ==  1:
    print(mul(n1,n2))

elif operator == 2:
    print(add(n1,n2))

elif operator == 3:
    print(sub(n1,n2))

elif operator == 4:
    print(power(n1,n2))

elif operator == 5:
    print(divide (n1,n2))

else:
    print("Error")