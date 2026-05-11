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

st.title("Calculator of two number")

# Input fields
n1 = st.number_input("Enter the first number:", value=0)
n2 = st.number_input("Enter the second number:", value=0)

# Select box for operations
operation = st.selectbox(
    "Operation",
    ("Add", "Subtract", "Multiply", "Power", "Divide")
)

# Button
if st.button("Show Result"):

    if operation == "Add":
        result = add(n1, n2)

    elif operation == "Subtract":
        result = sub(n1, n2)

    elif operation == "Multiply":
        result = mul(n1, n2)

    elif operation == "Power":
        result = power(n1, n2)

    elif operation == "Divide":
        result = divide(n1, n2)

    st.success(f"Result: {result}")