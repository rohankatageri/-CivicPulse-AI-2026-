import os
import psycopg
import streamlit as st
from dotenv import load_dotenv

load_dotenv()


def get_connection():

    database_url = os.getenv("SUPABASE_DB_URL")

    if not database_url:
        database_url = st.secrets.get("SUPABASE_DB_URL")

    if not database_url:
        raise ValueError(
            "Supabase database connection URL is missing."
        )

    return psycopg.connect(database_url)