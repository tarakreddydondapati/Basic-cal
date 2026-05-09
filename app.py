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
import streamlit as st

st.title('Calculator of two number')

#n1 = int(input("Enter the first number "))
n1 = int(st.number_input("Enter the first number:", key="num1"))

#n2 = int(input(" Enter the Second number "))
n2 = int(st.number_input("Enter the second number:", key="num2"))


st.write("Select the operation to do the two number")
st.write("Type 1 - Multiplication")
st.write("Type 2 - Addition")
st.write("Type 3 - subtraction")
st.write("Type 4 - Power / Exponential")
st.write("Type 5 - divide")


operator = int(st.number_input("Enter the Option from above", min_value=1, max_value=5, step=1))

if operator == 1:
    st.write(mul(n1, n2))

elif operator == 2:
    st.write(add(n1, n2))

elif operator == 3:
    st.write(sub(n1, n2))

elif operator == 4:
    st.write(power(n1, n2))

elif operator == 5:
    st.write(divide(n1, n2))

else:
    st.write("Error")