import streamlit as st
from PIL import Image
import tempfile

from ocr import extract_text
from utils import parse_details
from detector import detect_fraud

st.set_page_config(page_title="Fake UPI Detector")

st.title("Fake UPI Screenshot Detector")

uploaded = st.file_uploader(
    "Upload Screenshot",
    type=["png", "jpg", "jpeg"]
)

if uploaded:

    image = Image.open(uploaded)

    st.image(image, use_container_width=True)

    # Save uploaded image temporarily
    with tempfile.NamedTemporaryFile(delete=False, suffix=".png") as tmp:
        image.save(tmp.name)
        extracted = extract_text(tmp.name)

    details = parse_details(extracted)

    verdict, score, reasons = detect_fraud(details)

    st.subheader("Extracted Details")

    for key, value in details.items():
        st.write(f"**{key}:** {value}")

    with st.expander("Raw OCR Text"):
        for line in extracted:
            st.write(line)

    st.divider()

    st.header("Fraud Detection")

    st.metric("Fraud Score", f"{score}%")

    if verdict == "Likely Genuine":
        st.success(verdict)

    elif verdict == "Suspicious":
        st.warning(verdict)

    else:
        st.error(verdict)

    st.subheader("Reasons")

    if reasons:
        for reason in reasons:
            st.write("•", reason)
    else:
        st.write("No suspicious indicators found.")