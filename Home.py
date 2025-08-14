import sys
import platform

# Convert the detected OS to lowercase for a case-insensitive check
detected_os = platform.system().lower()

# If on Mac, create an alias for pysqlite3 to use the built-in sqlite3
if detected_os == "darwin":
  sys.modules["pysqlite3"] = __import__("sqlite3")
# Otherwise, on Linux/Windows, ensure sqlite3 uses the newer pysqlite3
else:
  __import__("pysqlite3")
  sys.modules["sqlite3"] = sys.modules.pop("pysqlite3")

import streamlit as st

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
