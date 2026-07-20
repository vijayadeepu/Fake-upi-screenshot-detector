def detect_fraud(details):

    score = 0
    reasons = []

    # Amount
    if details["Amount"] == "Not Found":
        score += 25
        reasons.append("Amount not detected")

    # UPI ID
    if details["UPI ID"] == "Not Found":
        score += 20
        reasons.append("UPI ID missing")

    # Transaction ID
    if details["Transaction ID"] == "Not Found":
        score += 30
        reasons.append("Transaction ID missing")

    # Date
    if details["Date"] == "Not Found":
        score += 10
        reasons.append("Date missing")

    # Time
    if details["Time"] == "Not Found":
        score += 10
        reasons.append("Time missing")

    # Final Verdict
    if score < 20:
        verdict = "Likely Genuine"

    elif score < 50:
        verdict = "Suspicious"

    else:
        verdict = "Likely Fake"

    return verdict, score, reasons