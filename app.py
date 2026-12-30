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

    .title-wrapper {
        font-size: 2.5em;
        font-weight: 900;
        margin-bottom: 5px;
    }

    .gold-title {
        background: linear-gradient(90deg, #bf953f, #fcf6ba, #b38728, #fbf5b7, #aa771c);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-shadow: 0px 0px 25px rgba(255, 215, 0, 0.35);
    }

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

    /* Animated Fireworks Burst Effect */
    @keyframes firework {
        0% { transform: translate(var(--x), var(--initialY)); width: var(--initialSize); opacity: 1; }
        50% { width: 0.5vmin; opacity: 1; }
        100% { width: var(--finalSize); opacity: 0; }
    }

    .firework, .firework::before, .firework::after {
        --initialSize: 0.5vmin;
        --finalSize: 45vmin;
        --particleSize: 0.35vmin;
        --color1: yellow;
        --color2: khaki;
        --color3: white;
        --color4: lime;
        --color5: gold;
        --color6: mediumseagreen;
        --y: -30vmin;
        --x: -50%;
        --initialY: 60vmin;
        content: "";
        animation: firework 2.2s infinite;
        position: fixed;
        top: 50%;
        left: 50%;
        transform: translate(-50%, var(--y));
        width: var(--initialSize);
        aspect-ratio: 1;
        background: 
            radial-gradient(circle, var(--color1) var(--particleSize), #0000 0) 50% 0%,
            radial-gradient(circle, var(--color2) var(--particleSize), #0000 0) 100% 50%,
            radial-gradient(circle, var(--color3) var(--particleSize), #0000 0) 50% 100%,
            radial-gradient(circle, var(--color4) var(--particleSize), #0000 0) 0% 50%,
            radial-gradient(circle, var(--color5) var(--particleSize), #0000 0) 80% 90%,
            radial-gradient(circle, var(--color6) var(--particleSize), #0000 0) 95% 90%,
            radial-gradient(circle, var(--color1) var(--particleSize), #0000 0) 90% 70%,
            radial-gradient(circle, var(--color2) var(--particleSize), #0000 0) 100% 60%,
            radial-gradient(circle, var(--color3) var(--particleSize), #0000 0) 55% 80%,
            radial-gradient(circle, var(--color4) var(--particleSize), #0000 0) 70% 77%,
            radial-gradient(circle, var(--color5) var(--particleSize), #0000 0) 22% 90%,
            radial-gradient(circle, var(--color6) var(--particleSize), #0000 0) 45% 90%,
            radial-gradient(circle, var(--color1) var(--particleSize), #0000 0) 33% 70%,
            radial-gradient(circle, var(--color2) var(--particleSize), #0000 0) 10% 60%,
            radial-gradient(circle, var(--color3) var(--particleSize), #0000 0) 31% 80%,
            radial-gradient(circle, var(--color4) var(--particleSize), #0000 0) 28% 77%,
            radial-gradient(circle, var(--color5) var(--particleSize), #0000 0) 13% 72%,
            radial-gradient(circle, var(--color6) var(--particleSize), #0000 0) 80% 10%,
            radial-gradient(circle, var(--color1) var(--particleSize), #0000 0) 95% 14%,
            radial-gradient(circle, var(--color2) var(--particleSize), #0000 0) 90% 23%,
            radial-gradient(circle, var(--color3) var(--particleSize), #0000 0) 100% 43%,
            radial-gradient(circle, var(--color4) var(--particleSize), #0000 0) 85% 27%,
            radial-gradient(circle, var(--color5) var(--particleSize), #0000 0) 77% 37%,
            radial-gradient(circle, var(--color6) var(--particleSize), #0000 0) 60% 7%,
            radial-gradient(circle, var(--color1) var(--particleSize), #0000 0) 22% 14%,
            radial-gradient(circle, var(--color1) var(--particleSize), #0000 0) 45% 20%,
            radial-gradient(circle, var(--color1) var(--particleSize), #0000 0) 33% 34%,
            radial-gradient(circle, var(--color1) var(--particleSize), #0000 0) 10% 29%,
            radial-gradient(circle, var(--color1) var(--particleSize), #0000 0) 31% 37%,
            radial-gradient(circle, var(--color1) var(--particleSize), #0000 0) 28% 7%,
            radial-gradient(circle, var(--color1) var(--particleSize), #0000 0) 13% 42%;
        background-size: var(--initialSize) var(--initialSize);
        background-repeat: no-repeat;
        pointer-events: none;
        z-index: 999;
    }

    .firework::before {
        --x: -50%;
        --y: -50%;
        --initialY: -50%;
        transform: translate(-50%, -50%) rotate(40deg) scale(1.3) rotateY(40deg);
    }

    .firework::after {
        --x: -50%;
        --y: -50%;
        --initialY: -50%;
        transform: translate(-50%, -50%) rotate(170deg) scale(1.15) rotateY(-30deg);
    }

    .firework:nth-child(2) {
        --x: 25vmin;
        --y: -35vmin;
        --color1: pink;
        --color2: violet;
        --color3: fuchsia;
        --color4: orchid;
        --color5: plum;
        --color6: lavender;
        animation-delay: -0.6s;
    }

    .firework:nth-child(3) {
        --x: -25vmin;
        --y: -25vmin;
        --color1: cyan;
        --color2: lightcyan;
        --color3: lightblue;
        --color4: PaleTurquoise;
        --color5: SkyBlue;
        --color6: lavender;
        animation-delay: -1.2s;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

HK_TZ = ZoneInfo("Asia/Hong_Kong")
TARGET_DATE = datetime(2027, 1, 1, 0, 0, 0, tzinfo=HK_TZ)

is_preview = st.query_params.get("preview") == "true"
placeholder = st.empty()

while True:
    now = datetime.now(HK_TZ)
    remaining = TARGET_DATE - now

    with placeholder.container():
        if remaining.total_seconds() > 0 and not is_preview:
            days = remaining.days
            hours, remainder = divmod(remaining.seconds, 3600)
            minutes, seconds = divmod(remainder, 60)

            st.markdown('<div class="badge">✨ VIP NEW YEAR COUNTDOWN ✨</div>', unsafe_allow_html=True)
            st.markdown(
                '<div class="title-wrapper">⏳ <span class="gold-title">Almost 2027!</span></div>',
                unsafe_allow_html=True,
            )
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

            st.markdown(
                """
                <div class="firework"></div>
                <div class="firework"></div>
                <div class="firework"></div>
                """,
                unsafe_allow_html=True,
            )

            st.markdown('<div class="badge">🥂 CHAPTER 2027 UNLOCKED 🥂</div>', unsafe_allow_html=True)
            st.markdown(
                '<div class="title-wrapper">🎆 <span class="gold-title">Happy New Year 2027!</span> 🎆</div>',
                unsafe_allow_html=True,
            )

            st.write("🎵 *Tap play for festive New Year music:*")
            st.audio(
                "https://wikimedia.org",
                format="audio/ogg",
                autoplay=True,
                loop=True,
            )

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
