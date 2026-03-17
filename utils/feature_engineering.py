import numpy as np
from collections import deque

shoulder_hist = deque(maxlen=5)
ear_ratio_hist = deque(maxlen=5)
neck_angle_hist = deque(maxlen=5)


def distance(a, b):
    return np.linalg.norm(np.array(a) - np.array(b))


def calculate_angle(a, b, c):

    a = np.array(a)
    b = np.array(b)
    c = np.array(c)

    ba = a - b
    bc = c - b

    cosine = np.dot(ba, bc) / (np.linalg.norm(ba) * np.linalg.norm(bc))
    cosine = np.clip(cosine, -1.0, 1.0)

    return np.degrees(np.arccos(cosine))


def frontal_features(l_shoulder, r_shoulder, l_ear, r_ear):

    shoulder_width = distance(l_shoulder, r_shoulder)

    shoulder_tilt = abs(l_shoulder[1] - r_shoulder[1]) / shoulder_width

    shoulder_mid = (
        (l_shoulder[0] + r_shoulder[0]) // 2,
        (l_shoulder[1] + r_shoulder[1]) // 2
    )

    ear_mid = (
        (l_ear[0] + r_ear[0]) // 2,
        (l_ear[1] + r_ear[1]) // 2
    )

    vertical_dist = abs(ear_mid[1] - shoulder_mid[1])

    ear_ratio = vertical_dist / shoulder_width

    shoulder_hist.append(shoulder_tilt)
    ear_ratio_hist.append(ear_ratio)

    return {
        "shoulder_tilt": np.median(shoulder_hist),
        "ear_ratio": np.median(ear_ratio_hist)
    }


def side_features(ear, shoulder):

    vertical_point = (shoulder[0], shoulder[1] - 100)

    angle = calculate_angle(ear, shoulder, vertical_point)

    neck_angle_hist.append(angle)

    return {
        "neck_angle": np.median(neck_angle_hist)
    }