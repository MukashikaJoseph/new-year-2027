import time
from datetime import datetime
from zoneinfo import ZoneInfo
import streamlit as st

st.set_page_config(
    page_title="🎆 Happy New Year 2027 | Joseph Mukashika",
    page_icon="🥂",
    layout="centered",
)

st.markdown(
    """
    <style>
    @import url('https://googleapis.com');

    html, body, [class*="css"] {
        font-family: 'Montserrat', sans-serif;
    }

    .stApp {
        background: radial-gradient(circle at top, #1b1464 0%, #09071a 60%, #000000 100%);
        color: white;
        text-align: center;
    }

    /* Glowing Gold Shimmer Title */
    .gold-title {
        font-size: 2.6em;
        font-weight: 900;
        background: linear-gradient(90deg, #bf953f, #fcf6ba, #b38728, #fbf5b7, #aa771c);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-shadow: 0px 0px 25px rgba(255, 215, 0, 0.35);
        margin-bottom: 5px;
    }

    /* Countdown Styling */
    [data-testid="stMetricLabel"] {
        color: #FFD700 !important;
        font-weight: 700 !important;
        letter-spacing: 1px;
        text-transform: uppercase;
        justify-content: center;
    }
    [data-testid="stMetricValue"] {
        color: #FFFFFF !important;
        font-size: 2.8em !important;
        font-weight: 900 !important;
        text-shadow: 0 0 15px rgba(255, 255, 255, 0.6);
    }

    /* Glassmorphism Celebration Card */
    .wish-box {
        background: rgba(255, 255, 255, 0.08);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border-radius: 20px;
        padding: 30px 22px;
        border: 1.5px solid rgba(255, 215, 0, 0.5);
        box-shadow: 0 8px 32px 0 rgba(255, 215, 0, 0.15);
        margin-top: 20px;
    }

    .badge {
        display: inline-block;
        background: rgba(255, 215, 0, 0.15);
        border: 1px solid #FFD700;
        color: #FFD700;
        padding: 5px 14px;
        border-radius: 50px;
        font-size: 0.85em;
        font-weight: 700;
        margin-bottom: 15px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# Set to Hong Kong Time (UTC+8)
HK_TZ = ZoneInfo("Asia/Hong_Kong")
TARGET_DATE = datetime(2027, 1, 1, 0, 0, 0, tzinfo=HK_TZ)

placeholder = st.empty()

while True:
    now = datetime.now(HK_TZ)
    remaining = TARGET_DATE - now

    with placeholder.container():
        if remaining.total_seconds() > 0:
            days = remaining.days
            hours, remainder = divmod(remaining.seconds, 3600)
            minutes, seconds = divmod(remainder, 60)

            st.markdown('<div class="badge">✨ VIP NEW YEAR COUNTDOWN ✨</div>', unsafe_allow_html=True)
            st.markdown('<div class="gold-title">⏳ Almost 2027!</div>', unsafe_allow_html=True)
            st.write("A special New Year surprise from **Joseph Mukashika** unlocks at midnight...")

            st.write("")
            col1, col2, col3, col4 = st.columns(4)
            col1.metric("Days", days)
            col2.metric("Hours", hours)
            col3.metric("Minutes", minutes)
            col4.metric("Seconds", seconds)

            st.write("")
            st.info("📲 Keep this tab open or bookmark it for midnight on Jan 1, 2027! 🎆")
        else:
            st.balloons()
            st.snow()
            st.markdown('<div class="badge">🥂 CHAPTER 2027 UNLOCKED 🥂</div>', unsafe_allow_html=True)
            st.markdown('<div class="gold-title">🎆 Happy New Year 2027! 🎆</div>', unsafe_allow_html=True)

            st.markdown(
                """
                <div class="wish-box">
                    <h3 style="color: #FFD700; margin-top: 0;">✨ Cheers to New Beginnings! ✨</h3>
                    <p style="font-size: 1.1em; line-height: 1.7; color: #f5f5f5;">
                        Goodbye 2026, hello 2027! May this new year bring you 
                        big breakthroughs, unstoppable joy, great health, and memories worth keeping forever.
                    </p>
                    <p style="color: #FFD700; font-weight: 700; font-size: 1.15em; margin-top: 20px; margin-bottom: 0;">
                        — Sent with love by Joseph Mukashika ❤️🐍
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )

            st.write("")
            col_a, col_b = st.columns(2)
            with col_a:
                if st.button("🎈 Pop More Balloons!", use_container_width=True):
                    st.balloons()
            with col_b:
                if st.button("❄️ Make It Sparkle!", use_container_width=True):
                    st.snow()
            break

    time.sleep(1)
