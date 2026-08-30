import streamlit as st

# 1. Define pages
home_page = st.Page("pages/home.py", title="Home", icon="🏠")
list_page = st.Page("pages/medicines.py", title="Medicines", icon="💊")
inventory_page = st.Page("pages/inventory.py", title="Inventory", icon="💊")
add_med = st.Page("pages/add.py", title="Add", icon="➕")
add_to_db = st.Page("pages/addtodb.py", title="AddToDB", icon="➕")
update_to_db = st.Page("pages/updatedb.py", title="UpdateMed", icon="❌")
del_from_db = st.Page("pages/deletedb.py", title="DeleteMed", icon="❌")


profile_page = st.Page("pages/profile.py", title="Profile", icon="⚙️")

# 2. Setup navigation with built-in menu (sidebar or top)
pg = st.navigation(
    {
        "Main": [home_page, list_page, inventory_page, add_med, add_to_db, update_to_db, del_from_db],
        "Account": [profile_page],
    },
    position="sidebar",  # Options: "sidebar" or "top"
)

# 3. Run the selected page
pg.run()