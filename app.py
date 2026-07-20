import streamlit as st
from PIL import Image
import tempfile
from ocr import extract_text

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

    st.subheader("OCR Result")

    for line in extracted:
        st.write(line)