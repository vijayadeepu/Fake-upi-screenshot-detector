def detect_fraud(details, ela_score):

    score = 0
    reasons = []

    if details["Amount"] == "Not Found":
        score += 25
        reasons.append("Amount not detected")

    if details["UPI ID"] == "Not Found":
        score += 20
        reasons.append("UPI ID missing")

    if details["Transaction ID"] == "Not Found":
        score += 30
        reasons.append("Transaction ID missing")

    if details["Date"] == "Not Found":
        score += 10
        reasons.append("Date missing")

    if details["Time"] == "Not Found":
        score += 10
        reasons.append("Time missing")

    # ELA
    if ela_score > 30:
        score += 25
        reasons.append("High ELA score (possible editing)")

    score = min(score, 100)

    if score < 20:
        verdict = "Likely Genuine"

    elif score < 50:
        verdict = "Suspicious"

    else:
        verdict = "Likely Fake"

    return verdict, score, reasons