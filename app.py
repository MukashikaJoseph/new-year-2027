import base64
import io
import math
import struct
import wave
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="🎆 Happy New Year 2027 | Joseph Mukashika",
    page_icon="🥂",
    layout="centered",
)

def make_new_year_music_b64():
    rate = 22050
    notes = [
        (392.00, 0.4), (523.25, 0.6), (523.25, 0.2), (523.25, 0.4),
        (659.25, 0.4), (587.33, 0.6), (523.25, 0.2), (587.33, 0.4),
        (659.25, 0.4), (523.25, 0.6), (523.25, 0.2), (659.25, 0.4),
        (783.99, 0.4), (880.00, 1.0),
    ]
    buf = io.BytesIO()
    with wave.open(buf, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(rate)
        frames = bytearray()
        for freq, dur in notes:
            total = int(rate * dur)
            for i in range(total):
                env = math.exp(-3.0 * (i / total))
                val = int(14000 * env * math.sin(2 * math.pi * freq * (i / rate)))
                frames.extend(struct.pack("<h", val))
        wf.writeframes(frames)
    return base64.b64encode(buf.getvalue()).decode("utf-8")

st.markdown(
    """
    <style>
    header[data-testid="stHeader"] { display: none; }
    .block-container {
        padding-top: 1.5rem !important;
        padding-bottom: 2rem !important;
        max-width: 440px !important;
    }
    .stApp {
        background: radial-gradient(circle at top center, #231963 0%, #0d0a24 55%, #05040f 100%);
        color: white;
        text-align: center;
    }
    .center-wrap {
        text-align: center;
        width: 100%;
    }
    .badge {
        display: inline-block;
        background: rgba(255, 215, 0, 0.12);
        border: 1px solid rgba(255, 215, 0, 0.7);
        color: #FFD700;
        padding: 5px 16px;
        border-radius: 50px;
        font-size: 0.78em;
        font-weight: 700;
        letter-spacing: 0.8px;
        margin-bottom: 12px;
    }
    .title-wrapper {
        font-size: 2.15em;
        font-weight: 900;
        line-height: 1.2;
        text-align: center;
        margin-bottom: 12px;
    }
    .gold-title {
        background: linear-gradient(90deg, #d4af37, #fff3b0, #c59b27, #fff3b0, #b8860b);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .wish-box {
        background: rgba(20, 18, 45, 0.65);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border-radius: 20px;
        padding: 24px 20px;
        border: 1.5px solid rgba(255, 215, 0, 0.55);
        box-shadow: 0 0 28px rgba(255, 215, 0, 0.14);
        margin-top: 10px;
        text-align: center;
    }
    .wish-title {
        color: #FFD700;
        font-size: 1.25em;
        font-weight: 800;
        margin-top: 0;
        margin-bottom: 14px;
        line-height: 1.35;
    }
    .wish-body {
        font-size: 0.98em;
        line-height: 1.65;
        color: #f2f2f2;
        margin-bottom: 16px;
    }
    .wish-sign {
        color: #FFD700;
        font-weight: 700;
        font-size: 1.02em;
        margin: 0;
    }
    div[data-testid="stHorizontalBlock"] {
        display: flex !important;
        flex-direction: row !important;
        flex-wrap: nowrap !important;
        gap: 10px !important;
    }
    div[data-testid="stHorizontalBlock"] > div[data-testid="column"] {
        width: 50% !important;
        flex: 1 1 50% !important;
        min-width: 0 !important;
    }
    div.stButton > button {
        background: rgba(255, 255, 255, 0.08) !important;
        color: #FFFFFF !important;
        border: 1px solid rgba(255, 215, 0, 0.45) !important;
        border-radius: 50px !important;
        padding: 0.55rem 0.6rem !important;
        font-size: 0.85em !important;
        font-weight: 600 !important;
        white-space: nowrap !important;
        box-shadow: 0 4px 14px rgba(0, 0, 0, 0.3) !important;
    }
    div.stButton > button:hover {
        border-color: #FFD700 !important;
        background: rgba(255, 215, 0, 0.15) !important;
    }
    @keyframes firework {
        0% { transform: translate(var(--x), 25vmin); width: 0.5vmin; opacity: 1; }
        50% { width: 0.5vmin; opacity: 1; }
        100% { width: 42vmin; opacity: 0; }
    }
    .firework, .firework::before, .firework::after {
        --color1: #FFD700;
        --color2: #FF69B4;
        --color3: #00FFFF;
        --color4: #ADFF2F;
        --y: -36vmin;
        --x: -50%;
        content: "";
        animation: firework 2.2s infinite;
        position: fixed;
        top: 22%;
        left: 50%;
        transform: translate(-50%, var(--y));
        width: 0.5vmin;
        aspect-ratio: 1;
        background:
            radial-gradient(circle, var(--color1) 0.4vmin, #0000 0) 50% 0%,
            radial-gradient(circle, var(--color2) 0.4vmin, #0000 0) 100% 50%,
            radial-gradient(circle, var(--color3) 0.4vmin, #0000 0) 50% 100%,
            radial-gradient(circle, var(--color4) 0.4vmin, #0000 0) 0% 50%,
            radial-gradient(circle, var(--color1) 0.4vmin, #0000 0) 80% 80%,
            radial-gradient(circle, var(--color2) 0.4vmin, #0000 0) 20% 80%,
            radial-gradient(circle, var(--color3) 0.4vmin, #0000 0) 80% 20%,
            radial-gradient(circle, var(--color4) 0.4vmin, #0000 0) 20% 20%;
        background-size: 0.5vmin 0.5vmin;
        background-repeat: no-repeat;
        pointer-events: none;
        z-index: 999;
    }
    .firework:nth-child(2) { --x: 26vmin; --y: -38vmin; animation-delay: -0.7s; }
    .firework:nth-child(3) { --x: -26vmin; --y: -34vmin; animation-delay: -1.4s; }
    </style>
    """,
    unsafe_allow_html=True,
)

is_preview = st.query_params.get("preview") == "true"
is_unlocked = st.query_params.get("unlocked") == "true"

if not (is_preview or is_unlocked):
    st.markdown('<div class="center-wrap"><div class="badge">✨ VIP NEW YEAR COUNTDOWN ✨</div></div>', unsafe_allow_html=True)
    st.markdown('<div class="title-wrapper">⏳ <span class="gold-title">Almost 2027!</span></div>', unsafe_allow_html=True)
    st.markdown('<p style="text-align:center; color:#e0e0e0;">A special New Year surprise from <b>Joseph Mukashika</b> unlocks at <b>00:00 your local time</b>...</p>', unsafe_allow_html=True)

    components.html(
        """
        <style>
            * { box-sizing: border-box; margin: 0; padding: 0; }
            body {
                font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
                color: white;
                text-align: center;
                background: transparent;
                padding: 4px 2px;
            }
            .grid {
                display: grid;
                grid-template-columns: repeat(4, minmax(0, 1fr));
                gap: 6px;
                width: 100%;
                max-width: 420px;
                margin: 8px auto 12px auto;
            }
            .card {
                background: rgba(255, 255, 255, 0.08);
                border: 1px solid rgba(255, 215, 0, 0.45);
                border-radius: 12px;
                padding: 10px 4px;
            }
            .num { font-size: 1.9em; font-weight: 900; color: #FFFFFF; line-height: 1.15; }
            .lbl { font-size: 0.68em; font-weight: 700; color: #FFD700; text-transform: uppercase; margin-top: 4px; letter-spacing: 0.5px; }
            #tz-label { font-size: 0.85em; color: #FFD700; }
        </style>
        <div class="grid">
            <div class="card"><div id="days" class="num">--</div><div class="lbl">Days</div></div>
            <div class="card"><div id="hours" class="num">--</div><div class="lbl">Hours</div></div>
            <div class="card"><div id="minutes" class="num">--</div><div class="lbl">Minutes</div></div>
            <div class="card"><div id="seconds" class="num">--</div><div class="lbl">Seconds</div></div>
        </div>
        <div id="tz-label"></div>
        <script>
            const target = new Date(2027, 0, 1, 0, 0, 0).getTime();
            const tz = Intl.DateTimeFormat().resolvedOptions().timeZone;
            document.getElementById("tz-label").innerText = "Synced to your local time (" + tz + ")";
            function updateCountdown() {
                const now = new Date().getTime();
                const diff = target - now;
                if (diff <= 0) {
                    const url = new URL(window.parent.location.href);
                    url.searchParams.set("unlocked", "true");
                    window.parent.location.href = url.toString();
                    return;
                }
                document.getElementById("days").innerText = Math.floor(diff / (1000 * 60 * 60 * 24));
                document.getElementById("hours").innerText = Math.floor((diff % (1000 * 60 * 60 * 24)) / (1000 * 60 * 60));
                document.getElementById("minutes").innerText = Math.floor((diff % (1000 * 60 * 60)) / (1000 * 60));
                document.getElementById("seconds").innerText = Math.floor((diff % (1000 * 60)) / 1000);
            }
            updateCountdown();
            setInterval(updateCountdown, 1000);
        </script>
        """,
        height=145,
    )
    st.info("📲 Keep this tab open or bookmark it for 00:00 on Jan 1, 2027! 🎆")

else:
    st.balloons()
    st.snow()
    st.markdown('<div class="firework"></div><div class="firework"></div><div class="firework"></div>', unsafe_allow_html=True)
    st.markdown('<div class="center-wrap"><div class="badge">🥂 CHAPTER 2027 UNLOCKED 🥂</div></div>', unsafe_allow_html=True)
    st.markdown('<div class="title-wrapper">🎆 <span class="gold-title">Happy New Year<br>2027!</span> 🎆</div>', unsafe_allow_html=True)

    audio_b64 = make_new_year_music_b64()
    components.html(
        f"""
        <div style="display:flex; align-items:center; gap:10px; background:rgba(255,255,255,0.08); border:1px solid rgba(255,215,0,0.45); border-radius:50px; padding:8px 16px; font-family:sans-serif; color:white;">
