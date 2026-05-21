import streamlit as st
import time

# Page configuration
st.set_page_config(
    page_title="Count-Up Timer",
    layout="centered"
)

# Custom styling
st.markdown("""
    <style>
    .main-title {
        text-align: center;
        font-size: 64px;
        font-weight: 900;
        margin-top: 60px;
        margin-bottom: 35px;
    }

    .timer {
        font-size: 150px;
        font-weight: bold;
        text-align: center;
        margin-top: 20px;
        margin-bottom: 45px;
        font-family: monospace;
    }

    .saved-time {
        font-size: 30px;
        text-align: center;
        margin-top: 20px;
        color: #4CAF50;
        font-weight: bold;
    }

    /* Make columns wider and centered */
    div[data-testid="column"] {
        padding-left: 12px;
        padding-right: 12px;
    }

    /* Large wide buttons */
    div.stButton > button {
        width: 100%;
        min-width: 220px;
        height: 90px;
        font-size: 30px;
        font-weight: 900;
        text-transform: uppercase;
        border-radius: 18px;
        letter-spacing: 1px;
    }
    </style>
""", unsafe_allow_html=True)

# Title centered above middle button
st.markdown(
    '<div class="main-title">⏱️ COUNT-UP TIMER</div>',
    unsafe_allow_html=True
)

# Initialize session state
if "running" not in st.session_state:
    st.session_state.running = False

if "start_time" not in st.session_state:
    st.session_state.start_time = 0

if "elapsed" not in st.session_state:
    st.session_state.elapsed = 0

if "saved_times" not in st.session_state:
    st.session_state.saved_times = []

# Create centered button area
left_space, col1, col2, col3, right_space = st.columns([1, 2, 2, 2, 1])

with col1:
    if st.button("START"):
        if not st.session_state.running:
            st.session_state.start_time = (
                time.time() - st.session_state.elapsed
            )
            st.session_state.running = True

with col2:
    if st.button("STOP"):
        if st.session_state.running:
            st.session_state.elapsed = int(
                time.time() - st.session_state.start_time
            )

            # Save timer value
            st.session_state.saved_times.append(
                st.session_state.elapsed
            )

            st.session_state.running = False

with col3:
    if st.button("RESET"):
        st.session_state.running = False
        st.session_state.elapsed = 0
        st.session_state.saved_times = []

# Timer display
timer_placeholder = st.empty()

# Live timer loop
while st.session_state.running:
    st.session_state.elapsed = int(
        time.time() - st.session_state.start_time
    )

    timer_placeholder.markdown(
        f'<div class="timer">{st.session_state.elapsed}</div>',
        unsafe_allow_html=True
    )

    time.sleep(1)
    st.rerun()

# Show timer when stopped
timer_placeholder.markdown(
    f'<div class="timer">{int(st.session_state.elapsed)}</div>',
    unsafe_allow_html=True
)

# Saved times section
if st.session_state.saved_times:
    st.markdown(
        "<h2 style='text-align:center;'>SAVED TIMES</h2>",
        unsafe_allow_html=True
    )

    for i, saved_time in enumerate(
        reversed(st.session_state.saved_times), start=1
    ):
        st.markdown(
            f"""
            <div class="saved-time">
                #{i} — {saved_time} SECONDS
            </div>
            """,
            unsafe_allow_html=True
        )
