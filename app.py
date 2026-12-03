import base64
import os
import random
import streamlit as st

st.set_page_config(
    page_title="Happy Birthday Guddu! ❤️",
    page_icon="💖",
    layout="centered",
)


# Helper to load local image cleanly with custom styling
def get_base64_image(image_path):
  if os.path.exists(image_path):
    with open(image_path, "rb") as img_file:
      return base64.b64encode(img_file.read()).decode()
  return None


# Deep Romantic Crimson & Rose-Gold Theme + Floating Hearts CSS
st.markdown(
    """
<style>
    .stApp {
        background: radial-gradient(circle at top, #4a0e2e 0%, #240415 55%, #0f0108 100%);
        color: #fff0f5;
        overflow-x: hidden;
    }
    @keyframes floatText {
        0% { transform: translateY(0px); }
        50% { transform: translateY(-8px); }
        100% { transform: translateY(0px); }
    }
    @keyframes riseHearts {
        0% { transform: translateY(100vh) scale(0.6); opacity: 0; }
        30% { opacity: 0.7; }
        100% { transform: translateY(-10vh) scale(1.2); opacity: 0; }
    }
    @keyframes hugBurst {
        0% { transform: translateY(105vh) scale(0.5) rotate(0deg); opacity: 1; }
        80% { opacity: 1; }
        100% { transform: translateY(-15vh) scale(1.4) rotate(25deg); opacity: 0; }
    }
    .heart-bg {
        position: fixed;
        bottom: -10px;
        font-size: 1.5rem;
        animation: riseHearts 8s infinite ease-in;
        z-index: 0;
        pointer-events: none;
    }
    .hug-heart {
        position: fixed;
        bottom: -20px;
        animation: hugBurst 3.5s ease-out forwards;
        z-index: 9999;
        pointer-events: none;
    }
    .hero-title {
        text-align: center;
        font-size: 2.7rem;
        font-weight: 800;
        background: linear-gradient(to right, #ffccd5, #ff758f, #ffb3c1);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: floatText 3s ease-in-out infinite;
        margin-top: 5px;
    }
    .sub-date {
        text-align: center;
        font-size: 0.95rem;
        color: #ffb3c1;
        letter-spacing: 3px;
        margin-bottom: 20px;
        text-transform: uppercase;
    }
    .romantic-card {
        background: rgba(255, 117, 143, 0.12);
        backdrop-filter: blur(14px);
        -webkit-backdrop-filter: blur(14px);
        border-radius: 22px;
        padding: 28px 22px;
        border: 1px solid rgba(255, 179, 193, 0.3);
        box-shadow: 0 10px 35px rgba(255, 77, 109, 0.25);
        text-align: center;
        margin: 18px 0;
        position: relative;
        z-index: 1;
    }
    .couple-photo {
        width: 220px;
        height: 220px;
        object-fit: cover;
        border-radius: 50%;
        border: 4px solid #ff758f;
        box-shadow: 0 0 25px rgba(255, 77, 109, 0.6);
        margin-bottom: 18px;
    }
    .love-letter {
        font-size: 1.12rem;
        line-height: 1.8;
        color: #fff0f3;
        font-style: italic;
    }
    .quote-badge {
        display: inline-block;
        background: rgba(255, 77, 109, 0.25);
        color: #ffccd5;
        padding: 6px 16px;
        border-radius: 20px;
        font-size: 0.9rem;
        margin-top: 15px;
        border: 1px solid rgba(255, 204, 213, 0.3);
    }
    div.stButton > button {
        background: linear-gradient(90deg, #c9184a, #ff4d6d, #ff758f);
        color: white;
        border: none;
        border-radius: 30px;
        padding: 13px 28px;
        font-size: 1.08rem;
        font-weight: 700;
        width: 100%;
        box-shadow: 0 6px 20px rgba(201, 24, 74, 0.45);
        transition: all 0.3s ease;
    }
</style>

<div class="heart-bg" style="left: 10%; animation-delay: 0s;">❤️</div>
<div class="heart-bg" style="left: 28%; animation-delay: 2s;">💖</div>
<div class="heart-bg" style="left: 52%; animation-delay: 4s;">✨</div>
<div class="heart-bg" style="left: 75%; animation-delay: 1.5s;">💕</div>
<div class="heart-bg" style="left: 90%; animation-delay: 3.5s;">❤️</div>
""",
    unsafe_allow_html=True,
)

# --- CUSTOMIZE HERE ---
BOYFRIEND_NAME = "Guddu"
PHOTO_FILENAME = (
    "guddu.jpeg"  
)
# ----------------------

ROMANTIC_NOTE = """
Happy Birthday, my love! ❤️<br><br>
Every single moment spent with you is my favorite memory. 
Your smile, your warmth, and the way you care for me bring endless happiness into my life.<br><br>
December 17th is a celebration of the best person I know. May every day ahead of you be filled with love, laughter, and everything your heart wishes for. 
Always yours, forever and beyond! 💖
"""

LOVE_REASONS = [
    "Your smile instantly melts away all my stress and makes my whole day brighter 🥰",
    "You understand me like no one else ever could and always stand by my side ❤️",
    "Time literally flies whenever I am talking to you or just being around you ✨",
    "Loving you is easily the best decision I have ever made in my life 💖",
    "You are my safe place, my best friend, and my entire heart 🌹",
]

if "opened" not in st.session_state:
  st.session_state.opened = False
if "reason" not in st.session_state:
  st.session_state.reason = ""

st.markdown(
    "<div class='sub-date'>✨ December 17 • Forever My Favorite Day ✨</div>",
    unsafe_allow_html=True,
)

if not st.session_state.opened:
  st.markdown(
      f"<h1 class='hero-title'>For My Dearest {BOYFRIEND_NAME} 💌</h1>",
      unsafe_allow_html=True,
  )
  st.markdown(
      """
    <div class='romantic-card'>
        <div style='font-size: 2.6rem; margin-bottom: 10px;'>🌹💝🌹</div>
        <p class='love-letter'>A little birthday surprise straight from my heart to yours...<br>Tap below to open ❤️</p>
    </div>
    """,
      unsafe_allow_html=True,
  )

  if st.button("Open My Heart ❤️"):
    st.session_state.opened = True
    st.rerun()

else:
  st.balloons()
  st.markdown(
      f"<h1 class='hero-title'>Happy Birthday,<br>{BOYFRIEND_NAME}! 🎂❤️</h1>",
      unsafe_allow_html=True,
  )

  img_base64 = get_base64_image(PHOTO_FILENAME)
  if img_base64:
    photo_html = f"<img src='data:image/jpeg;base64,{img_base64}' class='couple-photo'><br>"
  else:
    photo_html = (
        "<div style='font-size: 2.5rem; margin-bottom: 12px;'>💑✨🥂</div>"
    )

  st.markdown(
      f"""
    <div class='romantic-card'>
        {photo_html}
        <p class='love-letter'>{ROMANTIC_NOTE}</p>
        <div class='quote-badge'>Forever & Always Yours 💕</div>
    </div>
    """,
      unsafe_allow_html=True,
  )

  col1, col2 = st.columns(2)
  with col1:
    if st.button("Why I Love You 💌"):
      st.session_state.reason = random.choice(LOVE_REASONS)
  with col2:
    if st.button("Send Tight Hug 🤗"):
      st.session_state.reason = (
          "Sending the warmest, tightest virtual hug just for you, Guddu! 🤗❤️"
      )
      heart_emojis = ["❤️", "💖", "💕", "💗", "💓", "💞", "🥰"]
      hearts_html = "".join(
          f"<div class='hug-heart' style='left: {random.randint(2, 95)}%; "
          f"font-size: {random.uniform(1.4, 2.8):.1f}rem; "
          f"animation-delay: {random.uniform(0, 1.2):.2f}s;'>"
          f"{random.choice(heart_emojis)}</div>"
          for _ in range(35)
      )
      st.markdown(hearts_html, unsafe_allow_html=True)

  if st.session_state.reason:
    st.markdown(
        f"""
        <div class='romantic-card' style='padding: 18px; margin-top: 10px;'>
            <p style='font-size: 1.05rem; color: #ffccd5; margin: 0;'>{st.session_state.reason}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
