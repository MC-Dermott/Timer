import streamlit as st
import time

# -----------------------------
# Page setup
# -----------------------------
st.set_page_config(page_title="Count-Up Timer", layout="centered")

st.markdown("""
<style>

.main-title {
    text-align: center;
    font-size: 64px;
    font-weight: 900;
    margin-top: 40px;
    margin-bottom: 20px;
}

.timer-container {
    display: flex;
    justify-content: center;
    align-items: center;
    gap: 40px;
    margin-top: 40px;
}

.time-box {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;

    background: #f5f7fb;
    padding: 30px 50px;
    border-radius: 25px;
    min-width: 220px;
}

.time-number {
    font-size: 110px;
    font-weight: 900;
    font-family: monospace;
}

.time-label {
    font-size: 40px;
    font-weight: 800;
    text-transform: lowercase;
}

/* Buttons */
div.stButton > button {
    width: 100%;
    height: 90px;
    font-size: 30px;
    font-weight: 900;
    text-transform: uppercase;
    border-radius: 16px;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------
# Title
# -----------------------------
st.markdown('<div class="main-title">⏱️ COUNT-UP TIMER</div>', unsafe_allow_html=True)

# -----------------------------
# State
# -----------------------------
if "running" not in st.session_state:
    st.session_state.running = False
if "start_time" not in st.session_state:
    st.session_state.start_time = 0
if "elapsed" not in st.session_state:
    st.session_state.elapsed = 0
if "saved_times" not in st.session_state:
    st.session_state.saved_times = []

# -----------------------------
# Unit selection
# -----------------------------
unit = st.selectbox(
    "DISPLAY UNITS",
    ["Seconds", "Minutes", "Minutes and Seconds"]
)

# -----------------------------
# Formatter
# -----------------------------
def format_time(seconds, mode):

    if mode == "Seconds":
        return f"""
        <div class="timer-container">
            <div class="time-box">
                <div class="time-number">{seconds}</div>
                <div class="time-label">seconds</div>
            </div>
        </div>
        """

    elif mode == "Minutes":
        minutes = seconds // 60
        label = "minute" if minutes == 1 else "minutes"

        return f"""
        <div class="timer-container">
            <div class="time-box">
                <div class="time-number">{minutes}</div>
                <div class="time-label">{label}</div>
            </div>
        </div>
        """

    elif mode == "Minutes and Seconds":
        minutes = seconds // 60
        secs = seconds % 60

        min_label = "minute" if minutes == 1 else "minutes"
        sec_label = "second" if secs == 1 else "seconds"

        return f"""
        <div class="timer-container">
            <div class="time-box">
                <div class="time-number">{minutes}</div>
                <div class="time-label">{min_label}</div>
            </div>
            <div class="time-box">
                <div class="time-number">{secs}</div>
                <div class="time-label">{sec_label}</div>
            </div>
        </div>
        """

# -----------------------------
# Buttons
# -----------------------------
col1, col2, col3 = st.columns(3)

with col1:
    if st.button("START"):
        if not st.session_state.running:
            st.session_state.start_time = time.time() - st.session_state.elapsed
            st.session_state.running = True

with col2:
    if st.button("STOP"):
        if st.session_state.running:
            st.session_state.elapsed = int(time.time() - st.session_state.start_time)
            st.session_state.saved_times.append(st.session_state.elapsed)
            st.session_state.running = False

with col3:
    if st.button("RESET"):
        st.session_state.running = False
        st.session_state.elapsed = 0
        st.session_state.saved_times = []

# -----------------------------
# Display
# -----------------------------
placeholder = st.empty()

while st.session_state.running:
    st.session_state.elapsed = int(time.time() - st.session_state.start_time)

    html = format_time(st.session_state.elapsed, unit)

    placeholder.markdown(html, unsafe_allow_html=True)

    time.sleep(1)
    st.rerun()

# Static display when stopped
placeholder.markdown(
    format_time(st.session_state.elapsed, unit),
    unsafe_allow_html=True
)
