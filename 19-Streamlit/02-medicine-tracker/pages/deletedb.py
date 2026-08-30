import streamlit as st
from db.sqldb import sqlDb

st.title("Its a add medicine page.")

# 1. Create a form container using the 'with' statement
with st.form(key="medicine_form"):
    st.subheader("Please enter medicine details")
    
    # 2. Add single-line text inputs
    med_name = st.text_input(label="Medicine Name", placeholder="e.g. Paracetamel")
    
    # 4. Add the mandatory submit button
    submit_button = st.form_submit_button(label="Submit")

# 5. Process the form data after submission
if submit_button:
    if med_name:
        sqlDb.delete(med_name=med_name)
        st.success("Medicine Deleted successfully to inventory!")
    else:
        st.error("Please fill out all fields.")