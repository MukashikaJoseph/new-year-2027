import base64, io, math, struct, wave
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="🎆 Happy New Year 2027 | Joseph Mukashika", page_icon="🥂", layout="centered")

# Zambia's New Year is a single instant worldwide. The server clock decides
# whether the greeting is unlocked, not the visitor's browser time zone.
try:
    ZAMBIA_TZ = ZoneInfo("Africa/Lusaka")
except ZoneInfoNotFoundError:
    # Zambia observes Central Africa Time (UTC+2) at the target date.
    ZAMBIA_TZ = timezone(timedelta(hours=2), name="CAT")

# Temporary two-minute test mode
TEST_MODE = st.query_params.get("test") == "true"

if TEST_MODE:
    if "test_target" not in st.session_state:
        st.session_state["test_target"] = (
            datetime.now(ZAMBIA_TZ) + timedelta(minutes=2)
        )

    TARGET = st.session_state["test_target"]
else:
    TARGET = datetime(2027, 1, 1, 0, 0, 0, tzinfo=ZAMBIA_TZ)

def remaining_seconds(now=None):
    if now is None:
        now = datetime.now(ZAMBIA_TZ)
    return max(0, math.ceil((TARGET - now).total_seconds()))

def is_unlocked(now=None):
    return remaining_seconds(now) == 0

def make_music():
    rate = 22050
    notes = [(392,0.4),(523.25,0.6),(523.25,0.2),(523.25,0.4),(659.25,0.4),(587.33,0.6),(523.25,0.2),(587.33,0.4),(659.25,0.4),(523.25,0.6),(523.25,0.2),(659.25,0.4),(783.99,0.4),(880,1.0)]
    buf = io.BytesIO()
    with wave.open(buf, "wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(rate)
        frames = bytearray()
        for f, d in notes:
            tot = int(rate * d)
            for i in range(tot):
                val = int(14000 * math.exp(-3.0 * (i / tot)) * math.sin(2 * math.pi * f * (i / rate)))
                frames.extend(struct.pack("<h", val))
        wf.writeframes(frames)
    return base64.b64encode(buf.getvalue()).decode()

def el(t, a="", c=""):
    return f"<{t} {a}>{c}</{t}>" if a else f"<{t}>{c}</{t}>"

st.markdown(el("style", "", """
header[data-testid="stHeader"] { display: none; }
.block-container { padding-top: 1.5rem !important; max-width: 440px !important; }
.stApp { background: radial-gradient(circle at top, #231963 0%, #0d0a24 55%, #05040f 100%); color: white; text-align: center; }
.cw { text-align: center; width: 100%; }
.badge { display: inline-block; background: rgba(255,215,0,0.12); border: 1px solid rgba(255,215,0,0.7); color: #FFD700; padding: 5px 16px; border-radius: 50px; font-size: 0.78em; font-weight: 700; margin-bottom: 12px; }
.tw { font-size: 2.15em; font-weight: 900; line-height: 1.2; text-align: center; margin-bottom: 12px; }
.gt { background: linear-gradient(90deg, #d4af37, #fff3b0, #c59b27, #fff3b0, #b8860b); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }
.wbox { background: rgba(20,18,45,0.68); border-radius: 20px; padding: 24px 20px; border: 1.5px solid rgba(255,215,0,0.55); box-shadow: 0 0 28px rgba(255,215,0,0.14); margin-top: 10px; text-align: center; }
.wt { color: #FFD700; font-size: 1.25em; font-weight: 800; margin-bottom: 14px; line-height: 1.35; }
.wb { font-size: 0.98em; line-height: 1.65; color: #f2f2f2; margin-bottom: 16px; }
.ws { color: #FFD700; font-weight: 700; font-size: 1.02em; margin: 0; }
div[data-testid="stHorizontalBlock"] { display: flex !important; flex-direction: row !important; flex-wrap: nowrap !important; gap: 8px !important; width: 100% !important; }
div[data-testid="stHorizontalBlock"] > div { flex: 1 1 0px !important; min-width: 0 !important; width: auto !important; }
div.stButton > button { width: 100% !important; background: rgba(255,255,255,0.08) !important; color: #FFF !important; border: 1px solid rgba(255,215,0,0.45) !important; border-radius: 50px !important; padding: 0.5rem 0.3rem !important; font-size: 0.78em !important; font-weight: 600 !important; white-space: nowrap !important; overflow: hidden !important; text-overflow: ellipsis !important; }
@keyframes fw { 0% { transform: translate(var(--x), 25vmin); width: 0.5vmin; opacity: 1; } 50% { width: 0.5vmin; opacity: 1; } 100% { width: 42vmin; opacity: 0; } }
.fw, .fw::before, .fw::after { --c1:#FFD700; --c2:#FF69B4; --c3:#00FFFF; --c4:#ADFF2F; --y:-36vmin; --x:-50%; content:""; animation: fw 2.2s infinite; position:fixed; top:22%; left:50%; transform:translate(-50%,var(--y)); width:0.5vmin; aspect-ratio:1; background: radial-gradient(circle,var(--c1) 0.4vmin,#0000 0) 50% 0%, radial-gradient(circle,var(--c2) 0.4vmin,#0000 0) 100% 50%, radial-gradient(circle,var(--c3) 0.4vmin,#0000 0) 50% 100%, radial-gradient(circle,var(--c4) 0.4vmin,#0000 0) 0% 50%, radial-gradient(circle,var(--c1) 0.4vmin,#0000 0) 80% 80%, radial-gradient(circle,var(--c2) 0.4vmin,#0000 0) 20% 80%; background-size:0.5vmin 0.5vmin; background-repeat:no-repeat; pointer-events:none; z-index:999; }
.countdown-grid { display:grid; grid-template-columns:repeat(4,minmax(0,1fr)); gap:6px; max-width:420px; margin:8px auto 12px; }
.countdown-cell { background:rgba(255,255,255,0.08); border:1px solid rgba(255,215,0,0.45); border-radius:12px; padding:10px 4px; }
.countdown-number { font-size:1.9em; font-weight:900; color:white; }
.countdown-label { font-size:0.68em; font-weight:700; color:#FFD700; text-transform:uppercase; margin-top:4px; }
.countdown-zone { font-size:0.85em; color:#FFD700; text-align:center; }
.fw:nth-child(2) { --x: 26vmin; --y: -38vmin; animation-delay: -0.7s; }
.fw:nth-child(3) { --x: -26vmin; --y: -34vmin; animation-delay: -1.4s; }
"""), unsafe_allow_html=True)

# Keep the explicit preview URL for testing; ignore the old unlocked parameter.
preview = st.query_params.get("preview") == "true"

@st.fragment(run_every=1)
def show_countdown():
    seconds_left = remaining_seconds()
    if seconds_left == 0:
        # A full-app rerun switches from the countdown to the greeting.
        st.rerun()
        return

    days, remainder = divmod(seconds_left, 86400)
    hours, remainder = divmod(remainder, 3600)
    minutes, seconds = divmod(remainder, 60)
    boxes = "".join(
        el("div", 'class="countdown-cell"',
           el("div", 'class="countdown-number"', f"{value:02d}") +
           el("div", 'class="countdown-label"', label))
        for label, value in [
            ("Days", days), ("Hours", hours),
            ("Minutes", minutes), ("Seconds", seconds),
        ]
    )
    st.markdown(
        el("div", 'class="countdown-grid"', boxes) +
        el("div", 'class="countdown-zone"', "Synced to Zambia time (Africa/Lusaka, UTC+2)"),
        unsafe_allow_html=True,
    )

if not (preview or is_unlocked()):
    st.markdown(
        el("div", 'class="cw"', el("div", 'class="badge"', "✨ VIP NEW YEAR COUNTDOWN ✨")) +
        el("div", 'class="tw"', "⏳ " + el("span", 'class="gt"', "Almost 2027!")) +
        el("p", 'style="text-align:center;color:#e0e0e0;"',
           "A special New Year surprise from " + el("b", "", "Joseph Mukashika") +
           " unlocks at " + el("b", "", "00:00 Zambia time") + "..."),
        unsafe_allow_html=True,
    )
    show_countdown()
    st.info("📲 Keep this tab open or bookmark it for 00:00 Zambia time on Jan 1, 2027! 🎆")

else:
    st.balloons()
    st.snow()
    st.markdown("".join([el("div",'class="fw"',"") for _ in range(3)]) + el("div",'class="cw"',el("div",'class="badge"',"🥂 CHAPTER 2027 UNLOCKED 🥂")) + el("div",'class="tw"',"🎆 "+el("span",'class="gt"',"Happy New Year\n2027!")+" 🎆"), unsafe_allow_html=True)
    b64 = make_music()
    bar = el("div",'style="display:flex;align-items:center;gap:10px;background:rgba(255,255,255,0.08);border:1px solid rgba(255,215,0,0.45);border-radius:50px;padding:8px 16px;font-family:sans-serif;color:white;"', el("button",'id="pb" onclick="tp()" style="background:none;border:none;color:#FFD700;font-size:1.15em;cursor:pointer;"',"▶") + el("span",'style="font-size:0.85em;white-space:nowrap;"',"Auld Lang Syne (0:06)") + el("div",'style="flex:1;height:4px;background:rgba(255,255,255,0.2);border-radius:4px;overflow:hidden;"',el("div",'id="br" style="width:0%;height:100%;background:#FFD700;"',"")) + el("span",'style="color:#FFD700;"',"🔊") + el("audio",f'id="pl" autoplay loop src="data:audio/wav;base64,{b64}"',""))
    ajs = el("script","","const p=document.getElementById('pl'),b=document.getElementById('pb'),r=document.getElementById('br');p.onplay=()=>b.innerText='⏸';p.onpause=()=>b.innerText='▶';p.ontimeupdate=()=>{if(p.duration)r.style.width=(p.currentTime/p.duration*100)+'%'};function tp(){p.paused?p.play():p.pause();}")
    components.html(bar + ajs, height=54)
    st.markdown(el("div",'class="wbox"', el("div",'class="wt"',"✨ Mwapoleni! Umwaka Upya\nUmusuma 2027! ✨") + el("p",'class="wb"',"Goodbye 2026, hello 2027! Nangu ndi ukutali, umutima wandi uli na imwe. May this new year bring you big breakthroughs, unstoppable joy, great health, and endless blessings.") + el("p",'class="ws"',"— Sent with love by Joseph Mukashika ❤️")), unsafe_allow_html=True)
    st.write("")
    c1, c2 = st.columns(2)
    with c1:
        if st.button("🎈 Pop More Balloons!", key="b1", use_container_width=True): st.balloons()
    with c2:
        if st.button("❄️ Make It Sparkle!", key="b2", use_container_width=True): st.snow()
