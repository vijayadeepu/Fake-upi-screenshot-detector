import streamlit as st
from PIL import Image
import tempfile

from ocr import extract_text
from utils import parse_details
from detector import detect_fraud
from ela import ela_score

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
        with st.spinner("Analyzing screenshot..."):
            extracted = extract_text(tmp.name)

            details = parse_details(extracted)

            ela = ela_score(tmp.name)

            verdict, score, reasons = detect_fraud(details, ela)

    details = parse_details(extracted)
    ela = ela_score(tmp.name)

    verdict, score, reasons = detect_fraud(details, ela)

    st.subheader("Extracted Details")

    st.table(details)

    with st.expander("Raw OCR Text"):
        for line in extracted:
            st.write(line)

    st.divider()

    st.header("Fraud Detection")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Fraud Score", f"{score}%")

    with col2:
        st.metric("ELA Score", ela)

    if verdict == "Likely Genuine":
        st.success("✅ Likely Genuine")

    elif verdict == "Suspicious":
        st.warning("⚠️ Suspicious")

    else:
        st.error("❌ Likely Fake")    


    st.subheader("Reasons")

    if reasons:
        for reason in reasons:
            st.write("•", reason)
    else:
        st.write("No suspicious indicators found.")


    st.divider()

    st.caption(
        "Demo project • OCR + Rule Engine + Error Level Analysis (ELA)"
)