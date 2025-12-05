import streamlit as st

# --- Page Configuration ---
st.set_page_config(page_title="Login Page", page_icon="🔒")

# --- Title ---
st.title("🔒 Login Page")

# --- Login Form ---
with st.form(key='login_form'):
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    submit_button = st.form_submit_button("Login")

# --- Simple User Database (Dictionary) ---
# Replace this with a proper database for production
user_db = {
    "admin": "admin123",
    "user": "password123"
}

# --- Login Logic ---
if submit_button:
    if username in user_db and password == user_db[username]:
        st.success(f"Welcome, {username}!")
        st.balloons()  # Fun visual effect
    else:
        st.error("❌ Invalid username or password")
