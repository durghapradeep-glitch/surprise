import time
import streamlit as st

# Page setup (Mobile friendly centered layout)
st.set_page_config(
    page_title="Happy Birthday! Guddu❤️",
    page_icon="🎂",
    layout="centered",
)

# Custom CSS for romantic dark gradient, glowing text & glassmorphism card
st.markdown(
    """
<style>
    .stApp {
        background: linear-gradient(135deg, #1a0628 0%, #3a0ca3 50%, #7209b7 100%);
        color: #ffffff;
    }
    @keyframes float {
        0% { transform: translateY(0px); }
        50% { transform: translateY(-10px); }
        100% { transform: translateY(0px); }
    }
    .hero-title {
        text-align: center;
        font-size: 2.8rem;
        font-weight: 800;
        background: linear-gradient(to right, #ffccd5, #ffb703, #ff758f);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: float 3s ease-in-out infinite;
        margin-top: 10px;
    }
    .sub-date {
        text-align: center;
        font-size: 1.1rem;
        color: #ffccd5;
        letter-spacing: 2px;
        margin-bottom: 25px;
    }
    .glass-card {
        background: rgba(255, 255, 255, 0.12);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border-radius: 20px;
        padding: 25px;
        border: 1px solid rgba(255, 255, 255, 0.25);
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
        text-align: center;
        margin: 15px 0;
    }
    .love-note {
        font-size: 1.15rem;
        line-height: 1.7;
        color: #fff0f3;
    }
    /* Button styling */
    div.stButton > button {
        background: linear-gradient(90deg, #ff4d6d, #ff758f);
        color: white;
        border: none;
        border-radius: 30px;
        padding: 12px 30px;
        font-size: 1.1rem;
        font-weight: bold;
        width: 100%;
        box-shadow: 0 4px 15px rgba(255, 77, 109, 0.4);
    }
</style>
""",
    unsafe_allow_html=True,
)

# --- CUSTOMIZE HERE ---
BOYFRIEND_NAME = "Guddu" റാം
CUSTOM_MESSAGE = """
Happy Birthday to the person who makes every single day brighter! ✨<br><br>
December 17th is extra special because it gave the world you. 
Thank you for being my constant support, my favorite person, and my best friend. 
Here's to many more birthdays together! ❤️
"""
# ----------------------

# Session state for surprise reveal
if "opened" not in st.session_state:
  st.session_state.opened = False

st.markdown(
    "<div class='sub-date'>✨ DECEMBER 17TH SPECIAL ✨</div>",
    unsafe_allow_html=True,
)

if not st.session_state.opened:
  st.markdown(
      f"<h1 class='hero-title'>Hey {BOYFRIEND_NAME}! 🎁</h1>",
      unsafe_allow_html=True,
  )
  st.markdown(
      """
    <div class='glass-card'>
        <p class='love-note'>here is a small surprise for you...<br>Thazhe ulla button tap cheyyoo! 👇</p>
    </div>
    """,
      unsafe_allow_html=True,
  )

  if st.button("Tap to Open Your Surprise 🎉"):
    st.session_state.opened = True
    st.rerun()

else:
  # Trigger balloons on open
  st.balloons()

  st.markdown(
      f"<h1 class='hero-title'>Happy Birthday,<br>{BOYFRIEND_NAME}! 🎂</h1>",
      unsafe_allow_html=True,
  )

  st.markdown(
      f"""
    <div class='glass-card'>
        <div style='font-size: 3rem; margin-bottom: 10px;'>🥳💖✨</div>
        <p class='love-note'>{CUSTOM_MESSAGE}</p>
    </div>
    """,
      unsafe_allow_html=True,
  )

  col1, col2 = st.columns(2)
  with col1:
    if st.button("More Balloons 🎈"):
      st.balloons()
  with col2:
    if st.button("Magic Snow ❄️"):
      st.snow()
