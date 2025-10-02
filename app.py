import streamlit as st
import subprocess
import base64

st.set_page_config(page_title="Air Writing App ✍️", page_icon="📝", layout="centered")

# 🖼️ Function to display background image from local file
def set_bg_from_local(img_file):
    with open(img_file, "rb") as f:
        encoded = base64.b64encode(f.read()).decode()
    css = f"""
    <style>
    .stApp {{
        background-image: url("data:image/png;base64,{encoded}");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }}

    h1, p {{
        text-shadow: 1px 1px 4px black;
    }}
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)

# Set the background
set_bg_from_local("bg.png")

# ✍️ Stylish title
st.markdown("""
    <h1 style='text-align: center; color: #4CAF50; font-size: 3em;'>✍️ Welcome to Air Writing</h1>
    <p style='text-align: center; color: white; font-size: 1.2em;'>Write in the air and let AI recognize your handwriting!</p>
""", unsafe_allow_html=True)

# 🔄 Animation preview
st.image("https://cdn.dribbble.com/users/1186261/screenshots/4549111/writing.gif", use_column_width=True)


# 👉 Start button centered
st.markdown("<br><br>", unsafe_allow_html=True)
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    if st.button("Start Writing", use_container_width=True):
        st.info("Launching Air Writing... please wait!")

        try:
            subprocess.Popen([
                "start", "cmd", "/k",
                r"C:\Users\Admin\AppData\Local\Programs\Python\Python39\python.exe",
                r"C:\Users\Admin\Desktop\air\air_writing.py"
            ], shell=True)
            st.success("Air Writing started! Check the webcam window.")
        except Exception as e:
            st.error(f"Failed to start: {e}")
