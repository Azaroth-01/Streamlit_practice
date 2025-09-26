from pymongo import MongoClient
import streamlit as st
import os

@st.cache_resource
def get_db():

    uri = os.getenv("MONGO_URI")
    client = MongoClient(uri)
    return client["myapp"] 