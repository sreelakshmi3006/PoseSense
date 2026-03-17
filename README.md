# PoseSense — AI Posture Monitoring System

## Overview

**PoseSense** is a real-time AI posture monitoring application that analyzes body posture using computer vision. It uses **MediaPipe Pose** and **OpenCV** to detect body landmarks from a webcam feed and computes posture features to identify slouching, leaning, or forward-head posture.

The system provides **real-time posture scoring, feedback messages, and alerts** to help users maintain healthy sitting posture during prolonged computer usage.

A lightweight **Streamlit interface** provides a simple dashboard with a live camera feed and posture indicators.

---

## Key Features

* Real-time **pose detection using MediaPipe**
* **Frontal and side view posture analysis**
* Real-time **posture score (0–100)**
* **Actionable feedback messages**
* **Alert system** for prolonged poor posture
* Minimal and clean **Streamlit interface**
* Modular Python architecture suitable for extension

---

## System Architecture

```
Webcam Input
      ↓
Frame Capture (OpenCV)
      ↓
Pose Landmark Detection (MediaPipe)
      ↓
Feature Engineering
      ↓
Posture Classification Logic
      ↓
Posture Score Calculation
      ↓
Feedback & Alert System
      ↓
Streamlit Dashboard
```

---

## Pose Landmarks Used

PoseSense uses selected MediaPipe pose landmarks that are sufficient for posture estimation:

| Landmark       | Purpose            |
| -------------- | ------------------ |
| Left Ear       | Neck alignment     |
| Right Ear      | Neck alignment     |
| Left Shoulder  | Shoulder alignment |
| Right Shoulder | Shoulder alignment |

These landmarks allow reliable posture estimation without requiring the full skeleton.

---

## Feature Engineering

The system calculates different features depending on the user's orientation relative to the camera.

### Frontal View Features

1. **Ear–Shoulder Ratio**

Measures vertical distance between ear midpoint and shoulder midpoint.

Used for detecting **slouching posture**.

```
ear_ratio = vertical_distance(ear_mid, shoulder_mid) / shoulder_width
```

Interpretation:

| Value     | Meaning       |
| --------- | ------------- |
| > 0.55    | Good posture  |
| 0.48–0.55 | Slight slouch |
| < 0.48    | Poor posture  |

---

2. **Shoulder Tilt**

Measures vertical asymmetry between shoulders.

Used for detecting **leaning posture**.

```
shoulder_tilt = |left_shoulder_y - right_shoulder_y| / shoulder_width
```

---

### Side View Features

1. **Neck Angle**

Measures the angle between the line **shoulder → ear** and a vertical reference line.

Used for detecting **forward head posture**.

```
neck_angle = angle(ear, shoulder, vertical_reference)
```

Interpretation:

| Angle  | Meaning               |
| ------ | --------------------- |
| 0–10°  | Good posture          |
| 10–20° | Mild forward head     |
| >20°   | Poor posture          |
| >30°   | Extremely bad posture |

---

## Posture Scoring Logic

PoseSense uses a simple rule-based scoring system.

```
Posture Score = 100
```

### Frontal View

```
if ear_ratio < 0.48:
    score -= 30

if shoulder_tilt > 0.05:
    score -= 20
```

### Side View

```
if neck_angle > 20:
    score -= 30
```

Score interpretation:

| Score  | Meaning                 |
| ------ | ----------------------- |
| 80–100 | Good posture            |
| 60–79  | Minor correction needed |
| <60    | Poor posture            |

---

## Feedback System

PoseSense provides corrective messages based on detected posture issues.

| Condition                  | Feedback Message                                          |
| -------------------------- | --------------------------------------------------------- |
| Neck angle too large       | **"Pull your ears back to the level of your shoulders."** |
| Shoulder tilt high         | **"Stop leaning and sit upright."**                       |
| Ear–shoulder ratio too low | **"Loosen your shoulders and drop them."**                |

---

## Alert System

To prevent prolonged poor posture, PoseSense includes a timed alert system.

| Condition                                 | Action               |
| ----------------------------------------- | -------------------- |
| Extremely bad posture for **30 seconds**  | Short beep alert     |
| Extremely bad posture for **180 seconds** | Loud alert + message |

Critical message:

```
Stand up! Stretch! Sit upright!
```

Alerts are implemented using the **Windows `winsound` module**.

---

## Project Structure

```
PoseSense
│
├── app.py
├── requirements.txt
├── README.md
│
├── utils
│   ├── __init__.py
│   ├── pose_detector.py
│   ├── feature_engineering.py
│   ├── posture_scoring.py
│   └── alerts.py
│
└── assets
    └── human_body_vector.jpg
```

---

## Installation

Clone the repository:

```
git clone https://github.com/sreelakshmi3006/PoseSense.git
cd PoseSense
```

Install dependencies:

```
pip install -r requirements.txt
```

---

## Running the Application

Start the Streamlit app:

```
streamlit run app.py
```

Then open the browser window shown by Streamlit.

---

## Technologies Used

* Python
* OpenCV
* MediaPipe Pose
* NumPy
* Streamlit

---

## Future Improvements

Planned enhancements for PoseSense include:

### Posture Analytics

Long-term posture tracking to measure:

* Percentage of time spent in **good posture**
* Percentage of time spent in **bad posture**
* Percentage of time spent in **extremely bad posture**

This would allow users to evaluate posture habits over long work sessions.

---

### Additional Enhancements

Possible future features:

* Posture history dashboard
* Daily posture report
* CSV export of posture logs
* Calibration phase for personalized thresholds
* Deployable web version

---

## Motivation

Poor posture during long periods of computer usage can lead to:

* neck pain
* back pain
* spinal strain

PoseSense aims to provide **a lightweight real-time posture assistant** that helps users maintain healthy posture habits while working.

---

## License

MIT License
