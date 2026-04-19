import streamlit as st
from bank import Bank

bank = Bank()

st.title("🏦 Bank Management System")

menu = st.sidebar.selectbox("Menu", [
    "Create Account",
    "Deposit",
    "Withdraw",
    "Show Details",
    "Update",
    "Delete"
])


if menu == "Create Account":
    name = st.text_input("Name")
    age = st.number_input("Age", min_value=1)
    email = st.text_input("Email")
    pin = st.text_input("PIN", type="password")

    if st.button("Create"):
        user, msg = bank.create(name, age, email, pin)
        st.success(msg)
        if user:
            st.write("Account No:", user["accountNo."])


elif menu == "Deposit":
    acc = st.text_input("Account")
    pin = st.text_input("PIN", type="password")
    amt = st.number_input("Amount", min_value=1)

    if st.button("Deposit"):
        st.info(bank.deposit(acc, pin, amt))


elif menu == "Withdraw":
    acc = st.text_input("Account")
    pin = st.text_input("PIN", type="password")
    amt = st.number_input("Amount", min_value=1)

    if st.button("Withdraw"):
        st.info(bank.withdraw(acc, pin, amt))


elif menu == "Show Details":
    acc = st.text_input("Account")
    pin = st.text_input("PIN", type="password")

    if st.button("Show"):
        user = bank.find_user(acc, pin)
        st.json(user if user else "Not found")


elif menu == "Update":
    acc = st.text_input("Account")
    pin = st.text_input("Old PIN", type="password")
    name = st.text_input("New Name")
    email = st.text_input("New Email")
    new_pin = st.text_input("New PIN", type="password")

    if st.button("Update"):
        st.info(bank.update(acc, pin, name, email, new_pin))


elif menu == "Delete":
    acc = st.text_input("Account")
    pin = st.text_input("PIN", type="password")

    if st.button("Delete"):
        st.warning(bank.delete(acc, pin))
