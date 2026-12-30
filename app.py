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

def make_new_year_music():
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
    return buf.getvalue()

st.markdown(
    """
    <style>
    .stApp {
        background: radial-gradient(circle at top, #1b1464 0%, #09071a 60%, #000000 100%);
        color: white;
        text-align: center;
    }
    .title-wrapper {
        font-size: 2.4em;
        font-weight: 900;
        margin-bottom: 5px;
    }
    .gold-title {
        background: linear-gradient(90deg, #bf953f, #fcf6ba, #b38728, #fbf5b7, #aa771c);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .wish-box {
        background: rgba(255, 255, 255, 0.08);
        border-radius: 20px;
        padding: 28px 20px;
        border: 1.5px solid rgba(255, 215, 0, 0.5);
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
    @keyframes firework {
        0% { transform: translate(var(--x), 60vmin); width: 0.5vmin; opacity: 1; }
        50% { width: 0.5vmin; opacity: 1; }
        100% { width: 45vmin; opacity: 0; }
    }
    .firework, .firework::before, .firework::after {
        --color1: #FFD700;
        --color2: #FF69B4;
        --color3: #00FFFF;
        --color4: #ADFF2F;
        --y: -30vmin;
        --x: -50%;
        content: "";
        animation: firework 2s infinite;
        position: fixed;
        top: 50%;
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
    .firework:nth-child(2) {
        --x: 25vmin;
        --y: -35vmin;
        animation-delay: -0.7s;
    }
    .firework:nth-child(3) {
        --x: -25vmin;
        --y: -25vmin;
        animation-delay: -1.4s;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

is_preview = st.query_params.get("preview") == "true"
is_unlocked = st.query_params.get("unlocked") == "true"

if not (is_preview or is_unlocked):
    st.markdown('<div class="badge">✨ VIP NEW YEAR COUNTDOWN ✨</div>', unsafe_allow_html=True)
    st.markdown('<div class="title-wrapper">⏳ <span class="gold-title">Almost 2027!</span></div>', unsafe_allow_html=True)
    st.write("A special New Year surprise from **Joseph Mukashika** unlocks at **00:00 your local time**...")

    # Local-device countdown component (reads each visitor's phone/PC clock)
    components.html(
        """
        <div style="font-family: sans-serif; color: white; text-align: center; padding: 10px;">
            <div style="display: flex; justify-content: space-around; gap: 8px; margin: 15px 0;">
                <div style="background: rgba(255,255,255,0.08); border: 1px solid rgba(255,215,0,0.4); border-radius: 12px; padding: 12px; flex: 1;">
                    <div id="days" style="font-size: 2.2em; font-weight: 900; color: #FFFFFF;">--</div>
                    <div style="font-size: 0.8em; font-weight: 700; color: #FFD700; text-transform: uppercase;">Days</div>
                </div>
                <div style="background: rgba(255,255,255,0.08); border: 1px solid rgba(255,215,0,0.4); border-radius: 12px; padding: 12px; flex: 1;">
                    <div id="hours" style="font-size: 2.2em; font-weight: 900; color: #FFFFFF;">--</div>
                    <div style="font-size: 0.8em; font-weight: 700; color: #FFD700; text-transform: uppercase;">Hours</div>
                </div>
                <div style="background: rgba(255,255,255,0.08); border: 1px solid rgba(255,215,0,0.4); border-radius: 12px; padding: 12px; flex: 1;">
                    <div id="minutes" style="font-size: 2.2em; font-weight: 900; color: #FFFFFF;">--</div>
                    <div style="font-size: 0.8em; font-weight: 700; color: #FFD700; text-transform: uppercase;">Minutes</div>
                </div>
                <div style="background: rgba(255,255,255,0.08); border: 1px solid rgba(255,215,0,0.4); border-radius: 12px; padding: 12px; flex: 1;">
                    <div id="seconds" style="font-size: 2.2em; font-weight: 900; color: #FFFFFF;">--</div>
                    <div style="font-size: 0.8em; font-weight: 700; color: #FFD700; text-transform: uppercase;">Seconds</div>
                </div>
            </div>
            <div id="tz-label" style="font-size: 0.85em; color: #FFD700; margin-top: 8px;"></div>
        </div>

        <script>
            // Uses the visitor's own phone/computer local timezone automatically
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

                const d = Math.floor(diff / (1000 * 60 * 60 * 24));
                const h = Math.floor((diff % (1000 * 60 * 60 * 24)) / (1000 * 60 * 60));
                const m = Math.floor((diff % (1000 * 60 * 60)) / (1000 * 60));
                const s = Math.floor((diff % (1000 * 60)) / 1000);

                document.getElementById("days").innerText = d;
                document.getElementById("hours").innerText = h;
                document.getElementById("minutes").innerText = m;
                document.getElementById("seconds").innerText = s;
            }

            updateCountdown();
            setInterval(updateCountdown, 1000);
        </script>
        """,
        height=175,
    )

    st.info("📲 Keep this tab open or bookmark it for 00:00 on Jan 1, 2027! 🎆")

else:
    st.balloons()
    st.snow()
    st.markdown('<div class="firework"></div><div class="firework"></div><div class="firework"></div>', unsafe_allow_html=True)
    st.markdown('<div class="badge">🥂 CHAPTER 2027 UNLOCKED 🥂</div>', unsafe_allow_html=True)
    st.markdown('<div class="title-wrapper">🎆 <span class="gold-title">Happy New Year 2027!</span> 🎆</div>', unsafe_allow_html=True)
    st.write("🎵 *Tap play for festive Auld Lang Syne chimes:*")
    st.audio(make_new_year_music(), format="audio/wav", autoplay=True)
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
        if st.button("🎈 Pop More Balloons!", key="btn_balloons", use_container_width=True):
            st.balloons()
    with col_b:
        if st.button("❄️ Make It Sparkle!", key="btn_snow", use_container_width=True):
            st.snow()
