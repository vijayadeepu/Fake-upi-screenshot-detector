import re

def parse_details(lines):

    text = " ".join(lines)

    details = {
        "Amount": "Not Found",
        "UPI ID": "Not Found",
        "Transaction ID": "Not Found",
        "Date": "Not Found",
        "Time": "Not Found"
    }

    # Amount
    amount = re.search(r"[₹Rs\. ]+(\d+[.,]?\d*)", text)
    if amount:
        details["Amount"] = amount.group(1)

    # UPI ID
    upi = re.search(r"[A-Za-z0-9.\-_]+@[A-Za-z]+", text)
    if upi:
        details["UPI ID"] = upi.group()

    # Transaction ID (10–20 digits)
    txn = re.search(r"\b\d{10,20}\b", text)
    if txn:
        details["Transaction ID"] = txn.group()

    # Date
    date = re.search(r"\d{1,2}[/-]\d{1,2}[/-]\d{2,4}", text)
    if date:
        details["Date"] = date.group()

    # Time
    time = re.search(r"\d{1,2}:\d{2}", text)
    if time:
        details["Time"] = time.group()

    return details