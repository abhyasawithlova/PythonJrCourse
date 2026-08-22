import streamlit as st
from db.sqldb import sqlDb
st.title("List of the medicines in stock")

st.table(sqlDb.fetch())