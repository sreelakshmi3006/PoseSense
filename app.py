import streamlit as st
import cv2
import numpy as np

from utils.pose_detector import PoseDetector
from utils.feature_engineering import frontal_features, side_features
from utils.posture_scoring import frontal_score, side_score
from utils.alerts import PostureAlert

# -----------------------------
# Page Config
# -----------------------------
st.set_page_config(layout="wide")

# -----------------------------
# Custom Styling
# -----------------------------
st.markdown("""
<style>

/* Background */
.stApp {
    color: #00cccc;
}

/* Titles */
h1, h2, h3 {
    color: #00cccc;
}

/* Buttons */
.stButton>button {
    background-color: #00FFFF;
    color: black;
    border-radius: 8px;
    font-weight: bold;
    padding: 10px 20px;
}

/* Hover */
.stButton>button:hover {
    background-color: #00cccc;
    color: white;
}

/* Score styling */
.score {
    font-size: 36px;
    font-weight: bold;
    color: #07BABE;
}

/* Feedback text */
.feedback {
    font-size: 20px;
    color: #07BABE;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------
# Session State
# -----------------------------
if "webcam_running" not in st.session_state:
    st.session_state.webcam_running = False

# -----------------------------
# Title
# -----------------------------
st.title("PoseSense — AI Posture Monitor")

# -----------------------------
# Button for Webcam
# -----------------------------
col_start, col_stop = st.columns(2)

with col_start:
    if st.button("Start Webcam"):
        st.session_state.webcam_running = True

with col_stop:
    if st.button("Stop Webcam"):
        st.session_state.webcam_running = False

# -----------------------------
# Layout
# -----------------------------
col1, col2 = st.columns([2, 1])

# -----------------------------
# Initialize Systems
# -----------------------------
detector = PoseDetector()
alert_system = PostureAlert()

frame_placeholder = col1.empty()

# -----------------------------
# Webcam Logic
# -----------------------------
if st.session_state.webcam_running:
    st.success("Webcam Running")
else:
    st.warning("Webcam Stopped")

if st.session_state.webcam_running:

    cap = cv2.VideoCapture(0)

    while st.session_state.webcam_running:

        ret, frame = cap.read()
        if not ret:
            break

        results = detector.detect(frame)

        score = 100
        message = ""
        alert_msg = ""
        orientation = "FRONTAL"

        if results.pose_landmarks:

            h, w, _ = frame.shape
            lm = results.pose_landmarks.landmark

            ls = (int(lm[11].x*w), int(lm[11].y*h))
            rs = (int(lm[12].x*w), int(lm[12].y*h))
            le = (int(lm[7].x*w), int(lm[7].y*h))
            re = (int(lm[8].x*w), int(lm[8].y*h))

            shoulder_width = abs(ls[0] - rs[0])

            # Simple orientation detection
            if shoulder_width > 150:
                orientation = "FRONTAL"
            else:
                orientation = "SIDE"

            if orientation == "FRONTAL":

                features = frontal_features(ls, rs, le, re)
                score, message, extreme = frontal_score(features)

            else:

                shoulder = ls
                ear = le

                features = side_features(ear, shoulder)
                score, message, extreme = side_score(features)

            alert_msg = alert_system.update(extreme)

            # -----------------------------
            # Overlay Text
            # -----------------------------
            cv2.putText(frame, f"Orientation: {orientation}", (30,40),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,255,255), 2)

            cv2.putText(frame, f"Score: {score}", (30,80),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,255), 2)

            if message:
                cv2.putText(frame, message, (30,120),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,0,255), 2)

            if alert_msg:
                cv2.putText(frame, alert_msg, (30,160),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,0,255), 2)

        # Convert for Streamlit
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        frame_placeholder.image(frame)

    cap.release()

# -----------------------------
# Right Panel (Image + Info)
# -----------------------------
with col2:
    st.markdown("### Instructions")

    st.markdown("""
    - Make sure you are visible 
    - Ensure full upper body visibility  
    - Avoid rapid movements  
    """)

    st.image("assets/human_body_vector.jpg", use_container_width=True)