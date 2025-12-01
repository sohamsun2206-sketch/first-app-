import streamlit as st

# App title
st.title("Simple Calculator 🔢")

# Input numbers
num1 = st.number_input("Enter first number", value=0.0)
num2 = st.number_input("Enter second number", value=0.0)

# Operation selection
operation = st.selectbox(
    "Select operation",
    ("Add (+)", "Subtract (-)", "Multiply (×)", "Divide (÷)")
)

# Calculate when button is pressed
if st.button("Calculate"):
    if operation == "Add (+)":
        result = num1 + num2
        st.success(f"Result: {num1} + {num2} = {result}")
    elif operation == "Subtract (-)":
        result = num1 - num2
        st.success(f"Result: {num1} - {num2} = {result}")
    elif operation == "Multiply (×)":
        result = num1 * num2
        st.success(f"Result: {num1} × {num2} = {result}")
    elif operation == "Divide (÷)":
        if num2 == 0:
            st.error("Error: Cannot divide by zero.")
        else:
            result = num1 / num2
            st.success(f"Result: {num1} ÷ {num2} = {result}")
