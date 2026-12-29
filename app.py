
import streamlit as st
import time
import math
from datetime import datetime
from main import TrafficLight, DURATIONS, next_phase

st.set_page_config(
    page_title="Smart Traffic Light Control",
    page_icon="🚦",
    layout="wide"
)

# Shared Mahmud Ibrahim identity; the simulation stays independent.
from pathlib import Path
st.sidebar.image(str(Path(__file__).with_name("mi-lab-logo.webp")), width=100)
st.sidebar.caption("Mahmud Ibrahim · Lernstation 04")
st.sidebar.markdown("[← Mahmud Ibrahim · Portfolio](https://mahmud-ibrahim-tech.github.io/mahmud-ibrahim-tech/)")
with st.sidebar.expander("Weitere Stationen / Other stations"):
    st.markdown("[Robotics](https://mahmud-robotic-arm.streamlit.app/)\n\n[Automation](https://mahmud-industrial-automation.streamlit.app/)\n\n[Monitoring](https://mahmud-smart-factory.streamlit.app/)\n\n**Traffic · aktuell / current**\n\n[Cybersecurity](https://mahmud-industrial-security.streamlit.app/)")
st.sidebar.markdown("[Datenschutz und Nutzung](https://mahmud-ibrahim-tech.github.io/mahmud-ibrahim-tech/privacy.html)")
st.sidebar.divider()


st.title("🚦 Smart Traffic Light Control")
st.caption("Automatisierte Ampelsteuerung – Simulation")

defaults = {
    "phase": TrafficLight.RED,
    "remaining": DURATIONS[TrafficLight.RED],
    "running": False,
    "deadline": 0.0,
    "history": []
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

s = st.session_state

@st.fragment(run_every=1)
def dashboard():

    if s.running:
        while time.monotonic() >= s.deadline:
            s.phase = next_phase(s.phase)
            s.deadline += DURATIONS[s.phase]

            s.history.insert(0, {
                "Uhrzeit": datetime.now().strftime("%H:%M:%S"),
                "Signal": s.phase.value
            })

        s.history = s.history[:100]
        s.remaining = max(
            0, math.ceil(s.deadline - time.monotonic())
        )

    c1, c2, c3 = st.columns(3)

    if c1.button("▶ Start", disabled=s.running):
        s.running = True
        s.deadline = time.monotonic() + s.remaining
        st.rerun(scope="fragment")

    if c2.button("⏸ Pause", disabled=not s.running):
        s.running = False
        st.rerun(scope="fragment")

    if c3.button("🔄 Reset"):
        s.phase = TrafficLight.RED
        s.remaining = DURATIONS[s.phase]
        s.running = False
        s.history = []
        st.rerun(scope="fragment")

    red = s.phase in [
        TrafficLight.RED, TrafficLight.RED_YELLOW
    ]

    yellow = s.phase in [
        TrafficLight.YELLOW, TrafficLight.RED_YELLOW
    ]

    green = s.phase == TrafficLight.GREEN

    colors = [
        "#ff3030" if red else "#303030",
        "#ffce00" if yellow else "#303030",
        "#00df70" if green else "#303030"
    ]

    left, right = st.columns(2)

    with left:
        st.subheader("Ampelsignal")

        lights = "".join(
            f'<div style="width:85px;height:85px;'
            f'border-radius:50%;background:{color};'
            f'margin:15px auto;"></div>'
            for color in colors
        )

        st.markdown(
            f'<div style="background:#171717;'
            f'width:130px;padding:10px;'
            f'border-radius:25px;margin:auto;">'
            f'{lights}</div>',
            unsafe_allow_html=True
        )

    with right:
        st.subheader("Systemstatus")

        st.metric("Aktuelle Phase", s.phase.value)
        st.metric("Restzeit", f"{s.remaining} Sekunden")

        if s.running:
            st.success("System aktiv")
        else:
            st.info("System pausiert")

        st.progress(
            s.remaining / DURATIONS[s.phase]
        )

    st.divider()
    st.subheader("Schaltprotokoll")

    if s.history:
        st.dataframe(s.history, hide_index=True)
    else:
        st.info("Noch keine Schaltvorgänge.")

dashboard()

st.sidebar.header("Schaltzeiten")

for phase, duration in DURATIONS.items():
    st.sidebar.write(f"{phase.value}: {duration} s")

st.sidebar.caption(
    "Lernprojekt – keine reale Verkehrssteuerung."
)