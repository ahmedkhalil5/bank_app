import streamlit as st

st.title("Bank System 🏦")

if "accounts" not in st.session_state:
    st.session_state.accounts = []

menu = st.sidebar.selectbox(
    "Choose Action",
    ["Create Account", "Deposit", "Withdraw", "Check Balance", "Show Accounts"]
)

if menu == "Create Account":
    st.header("Create Account")

    name = st.text_input("Name")
    balance = st.number_input("Initial Balance", min_value=0.0)

    if st.button("Create"):
        account = {
            "name": name,
            "balance": balance
        }

        st.session_state.accounts.append(account)
        st.success("Account Created Successfully ✅")


elif menu == "Deposit":
    st.header("Deposit")

    name = st.text_input("Account Name")
    amount = st.number_input("Deposit Amount", min_value=0.0)

    if st.button("Deposit"):
        found = False

        for acc in st.session_state.accounts:
            if acc["name"] == name:
                acc["balance"] += amount
                found = True
                st.success("Deposit Successful ✅")
                st.write("New Balance =", acc["balance"])
                break

        if not found:
            st.error("Account Not Found ❌")


elif menu == "Withdraw":
    st.header("Withdraw")

    name = st.text_input("Account Name")
    amount = st.number_input("Withdraw Amount", min_value=0.0)

    if st.button("Withdraw"):
        found = False

        for acc in st.session_state.accounts:
            if acc["name"] == name:
                found = True

                if acc["balance"] >= amount:
                    acc["balance"] -= amount
                    st.success("Withdraw Successful ✅")
                    st.write("New Balance =", acc["balance"])
                else:
                    st.error("Insufficient Balance ❌")

                break

        if not found:
            st.error("Account Not Found ❌")


elif menu == "Check Balance":
    st.header("Check Balance")

    name = st.text_input("Account Name")

    if st.button("Check"):
        found = False

        for acc in st.session_state.accounts:
            if acc["name"] == name:
                found = True
                st.write("Balance =", acc["balance"])
                break

        if not found:
            st.error("Account Not Found ❌")


elif menu == "Show Accounts":
    st.header("All Accounts")

    if len(st.session_state.accounts) == 0:
        st.warning("No accounts yet")
    else:
        for acc in st.session_state.accounts:
            st.write("Name:", acc["name"])
            st.write("Balance:", acc["balance"])
            st.write("---")