'''
__import__("pysqlite3")
import sys

sys.modules["sqlite3"] = sys.modules.pop("pysqlite3")
'''
import streamlit as st
import re
import os
import yaml
from dotenv import load_dotenv
from src.crew_ai.crew import CrewAi
from crewai import Crew


st.set_page_config(layout="centered")

st.logo(
    "assets/echo_logo_light.png",
    size="large",
    link=None,
    icon_image="assets/logo.png",
)

st.markdown(
    """
    <style>  

    div[data-testid="stHorizontalBlock"] > div {
        background-color: #F0F2F6;
        padding: 20px;
        border-radius: 10px;
    }

    textarea {
        background-color: #fff !important;
    }    

    [data-testid="stFileUploaderDropzone"] {
        background-color: #fff !important;
        padding: 10px !important;
        border-radius: 8px !important;
    }

    </style>
    """,
    unsafe_allow_html=True,
)
