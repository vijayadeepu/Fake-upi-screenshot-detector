import streamlit as st
from PIL import Image

st.set_page_config(page_title="Fake UPI Detector")

st.title("Fake UPI Screenshot Detector")

uploaded = st.file_uploader(
    "Upload Screenshot",
    type=["png", "jpg", "jpeg"]
)

if uploaded:

    image = Image.open(uploaded)

    st.image(image, use_container_width=True)

    st.success("Image Loaded Successfully")