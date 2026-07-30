import streamlit as st

# Setup the app page layout
st.set_page_config(page_title="Eco-Cafe Management", page_icon="🌱")
st.title("🌱 The Eco-Cafe Management System")

# Cafe Menu Database
menu = {
    "Espresso": 120,
    "Green Tea": 90,
    "Avocado Toast": 250,
    "Vegan Muffin": 150,
    "Iced Latte": 180
}

# Sidebar Display Menu
st.sidebar.header("📋 Today's Menu")
for item, price in menu.items():
    st.sidebar.write(f"**{item}**: Rs. {price}")

# Order Session State Initialization
if "cart" not in st.session_state:
    st.session_state.cart = {}

st.subheader("🛒 Place Your Order")
selected_item = st.selectbox("Choose an item to add:", list(menu.keys()))
quantity = st.number_input("Select Quantity:", min_value=1, max_value=20, value=1)

if st.button("➕ Add to Cart"):
    if selected_item in st.session_state.cart:
        st.session_state.cart[selected_item] += quantity
    else:
        st.session_state.cart[selected_item] = quantity
    st.success(f"Added {quantity}x {selected_item} to cart!")

# Display Receipt Bill
if st.session_state.cart:
    st.markdown("---")
    st.subheader("🧾 Your Final Bill Receipt")
    total_amount = 0
    
    for item, qty in st.session_state.cart.items():
        cost = menu[item] * qty
        total_amount += cost
        st.write(f"🔹 **{item}** (x{qty}) — Rs. {cost}")
        
    st.markdown(f"### **Total Amount to Pay: Rs. {total_amount}**")
    
    if st.button("🗑️ Clear Order"):
        st.session_state.cart = {}
        st.rerun()
