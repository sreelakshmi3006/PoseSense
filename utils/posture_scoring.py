def frontal_score(features):

    score = 100
    message = ""

    ear_ratio = features["ear_ratio"]
    shoulder_tilt = features["shoulder_tilt"]

    if ear_ratio < 0.48:
        score -= 30
        message = "Loosen your shoulders and drop them."

    if shoulder_tilt > 0.05:
        score -= 20
        message = "Stop leaning and sit upright."

    extreme = ear_ratio < 0.42

    return score, message, extreme


def side_score(features):

    score = 100
    message = ""

    neck_angle = features["neck_angle"]

    if neck_angle > 20:
        score -= 30
        message = "Pull your ears back to the level of your shoulders."

    extreme = neck_angle > 30

    return score, message, extreme