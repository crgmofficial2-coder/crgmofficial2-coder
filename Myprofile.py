
import streamlit as st

st.set_page_config(
    page_title="My Personal Profile",
    page_icon="👤",
    layout="centered"
)

st.title("MY PERSONAL PROFILE")
st.subheader("Welcome to my personal website!")

st.divider()

col1, col2 = st.columns([1, 2])

with col1:
    st.image("Profile.jpg", width=180)

with col2:
    st.header("Caesar Rian G. Murio")
    st.write("Mechanical Engineering Student")
    st.write("BSME 2A")

st.divider()

st.header("👋 About Me")

st.write("""
Hello! My name is Caesar Rian G. Murio.

I am a Mechanical Engineering student
interested in programming, technology,
and creative problem-solving.
""")

st.divider()

st.header("🛠️ My Skills")

st.write("🐍 Python Programming")
st.write("💻 Streamlit")
st.write("⚙️ Mechanical Engineering")
st.write("🌐 GitHub")

st.divider()

st.header("🎮 My Hobbies")

st.write("""
- Learning new technologies
- Exploring programming
- Solving problems
- Discovering new things
""")

st.divider()

st.header("🚀 My Project")

st.subheader("ARE-YOU-HUMAN?")

st.write("""
An interactive questionnaire created
using Python and Streamlit.
""")

st.link_button(
    "Visit My GitHub",
    "https://github.com/crgmofficial2-coder"
)

st.divider()

st.caption("Created by Caesar Rian G. Murio | BSME 2A")
