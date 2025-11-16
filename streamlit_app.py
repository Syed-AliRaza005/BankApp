import streamlit as st
import requests

# FastAPI backend URL
FASTAPI_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="BankApp", layout="centered")

st.title("🏦 BankApp")

# --- Authentication Section ---
st.header("Login")
with st.form("login_form"):
    name = st.text_input("Name")
    pin_number = st.text_input("PIN Number", type="password")
    login_button = st.form_submit_button("Login")

    if login_button:
        try:
            response = requests.post(f"{FASTAPI_URL}/authenticate", json={"name": name, "pin_number": pin_number})
            if response.status_code == 200:
                st.session_state["authenticated"] = True
                st.session_state["user_name"] = name
                st.session_state["bank_balance"] = response.json()["bank_balance"]
                st.success(f"Welcome, {name}! Your balance is ${st.session_state['bank_balance']:.2f}")
            else:
                st.error(f"Login failed: {response.json().get('detail', 'Invalid credentials')}")
        except requests.exceptions.ConnectionError:
            st.error("Could not connect to the FastAPI backend. Please ensure it is running.")

# --- Bank Transfer Section (only if authenticated) ---
if st.session_state.get("authenticated"):
    st.header("Bank Transfer")
    st.write(f"Current Balance: ${st.session_state['bank_balance']:.2f}")

    with st.form("transfer_form"):
        receipents_name = st.text_input("Recipient's Name")
        amount = st.number_input("Amount to Transfer", min_value=0.01, format="%.2f")
        transfer_button = st.form_submit_button("Transfer")

        if transfer_button:
            try:
                response = requests.post(
                    f"{FASTAPI_URL}/bank-transfer",
                    json={
                        "sender_name": st.session_state["user_name"],
                        "pin_number": pin_number, # Using the pin from login, ideally should be re-entered or tokenized
                        "receipents_name": receipents_name,
                        "amount": amount,
                    },
                )
                if response.status_code == 200:
                    st.success("Transfer successful!")
                    # Update sender's balance in session state
                    st.session_state["bank_balance"] = response.json()["new_sender_balance"]
                    st.write(f"Your new balance: ${st.session_state['bank_balance']:.2f}")

                    # Authenticate receiver to show their updated balance (as per requirement 6 & 7)
                    st.subheader(f"Recipient {receipents_name}'s Balance (after transfer):")
                    receiver_auth_response = requests.post(
                        f"{FASTAPI_URL}/authenticate",
                        json={"name": receipents_name, "pin_number": "any_pin_for_display_only"} # PIN is not validated for this display
                    )
                    if receiver_auth_response.status_code == 200:
                        st.info(f"{receipents_name}'s new balance: ${receiver_auth_response.json()['bank_balance']:.2f}")
                    else:
                        st.warning(f"Could not retrieve {receipents_name}'s balance.")

                else:
                    st.error(f"Transfer failed: {response.json().get('detail', 'An error occurred')}")
            except requests.exceptions.ConnectionError:
                st.error("Could not connect to the FastAPI backend. Please ensure it is running.")
else:
    st.info("Please login to perform bank transfers.")

# --- Logout Button ---
if st.session_state.get("authenticated"):
    if st.button("Logout"):
        for key in list(st.session_state.keys()):
            del st.session_state[key]
        st.success("Logged out successfully.")
        st.rerun()
