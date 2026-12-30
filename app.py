import time
from datetime import datetime
from zoneinfo import ZoneInfo
import streamlit as st

st.set_page_config(
    page_title="🎉 Happy New Year 2027!",
    page_icon="🎆",
    layout="centered",
)

st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
        color: white;
        text-align: center;
    }
    /* Make countdown labels and numbers bright & readable */
    [data-testid="stMetricLabel"] {
        color: #FFD700 !important;
        font-size: 1.1em !important;
        justify-content: center;
    }
    [data-testid="stMetricValue"] {
        color: #FFFFFF !important;
        font-size: 2.5em !important;
    }
    .wish-box {
        background: rgba(255, 255, 255, 0.12);
        border-radius: 15px;
        padding: 25px;
        border: 1px solid rgba(255, 215, 0, 0.5);
        margin-top: 20px;
    }
    h1 {
        color: #FFD700;
        font-size: 2.3em;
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

            st.title("⏳ Almost 2027!")
            st.write("A special New Year surprise from Joseph is locked until midnight...")

            col1, col2, col3, col4 = st.columns(4)
            col1.metric("Days", days)
            col2.metric("Hours", hours)
            col3.metric("Minutes", minutes)
            col4.metric("Seconds", seconds)

            st.info("Bookmark this link and open it on January 1, 2027! 🎆")
        else:
            st.balloons()
            st.title("🎆 Happy New Year 2027! 🎆")

            st.markdown(
                """
                <div class="wish-box">
                    <h3>✨ Wishing You an Amazing 2027! ✨</h3>
                    <p style="font-size: 1.1em; line-height: 1.6; color: white;">
                        Goodbye 2026, hello 2027! May this new year bring you 
                        endless joy, good health, big wins, and unforgettable memories.
                    </p>
                    <p style="color: #FFD700; font-weight: bold; margin-top: 15px;">
                        — Warm wishes from Joseph Mukashika ❤️
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )
            break

    time.sleep(1)
