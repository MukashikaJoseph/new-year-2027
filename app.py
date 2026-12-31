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
