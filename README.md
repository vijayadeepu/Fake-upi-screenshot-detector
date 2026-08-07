# Fake UPI Screenshot Detector

A lightweight proof-of-concept application that analyzes UPI payment screenshots and flags potentially manipulated images using OCR, rule-based validation, and basic image forensics.

> **Disclaimer:** This project is intended for educational and portfolio purposes. It is **not** a production-grade fraud detection system and should not be used as the sole basis for financial or legal decisions.

---

## Features

* Upload UPI payment screenshots
* Extract text using OCR (EasyOCR)
* Identify key payment details:

  * Amount
  * UPI ID
  * Transaction ID
  * Date
  * Time
* Perform Error Level Analysis (ELA) to detect possible image manipulation
* Generate a fraud score based on rule-based checks
* Display:

  * Fraud score
  * Verdict
  * Reasons for the decision
  * Raw OCR output

---

## Demo Workflow

```text
Upload Screenshot
        │
        ▼
 OCR Text Extraction
        │
        ▼
 Payment Detail Parsing
        │
        ▼
 Error Level Analysis (ELA)
        │
        ▼
 Rule-Based Fraud Detection
        │
        ▼
 Fraud Score + Verdict
```

---

## Tech Stack

* Python 3.12+
* Streamlit
* EasyOCR
* OpenCV
* Pillow
* NumPy
* Pandas

---

## Screenshots

### 1. Home Screen

The landing page allows users to upload a UPI payment screenshot for analysis.

![Home Screen](screenshots/photo_2026-08-07_17-51-34.jpg)

---

### 2. Screenshot Uploaded

After selecting an image, the uploaded screenshot is displayed before analysis begins.

![Screenshot Uploaded](screenshots/photo_2026-08-07_17-51-54.jpg)

---

### 3. Analysis Results

The application extracts payment details, calculates the fraud score, performs Error Level Analysis (ELA), and provides a final verdict with supporting reasons.

![Analysis Results](screenshots/photo_2026-08-07_17-51-49.jpg)

## Project Structure

```text
fake-upi-detector/
│
├── app.py               # Streamlit application
├── detector.py          # Fraud scoring engine
├── ela.py               # Error Level Analysis
├── ocr.py               # OCR extraction
├── utils.py             # Payment detail parser
├── sample_images/
├── .gitignore
└── README.md
```

---

## Installation

Clone the repository:

```bash
https://github.com/Vijayadeep19/Fake-upi-screenshot-detector.git
cd fake-upi-detector
```

Create a virtual environment:

### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

Install dependencies:

```bash
pip install streamlit easyocr opencv-python pillow numpy pandas
```

---

## Run the Application

```bash
streamlit run app.py
```

Open the URL displayed in your terminal (typically `http://localhost:8501`).

---

## Detection Pipeline

### 1. OCR

Extracts text from the uploaded screenshot using EasyOCR.

### 2. Information Extraction

Uses regular expressions to identify:

* Payment amount
* UPI ID
* Transaction ID
* Date
* Time

### 3. Error Level Analysis

Performs JPEG recompression analysis to identify regions that may have been edited.

### 4. Rule-Based Scoring

Assigns a fraud score based on:

* Missing payment information
* OCR extraction results
* High ELA score

---

## Sample Output

```text
Extracted Details

Amount           ₹500
UPI ID           abc@oksbi
Transaction ID   123456789012
Date             21/07/2026
Time             10:45

Fraud Score: 35%

Verdict:
⚠️ Suspicious

Reasons:
• Date missing
• High ELA score
```

---

## Current Limitations

* Rule-based detection only
* OCR accuracy depends on image quality
* ELA is not reliable for all edited images
* Does not verify transactions against banking APIs
* Optimized primarily for English-language screenshots

---

## Contributing

Contributions are welcome. Feel free to fork the repository, open issues, or submit pull requests for improvements.

---

## License

This project is released under the MIT License.

---
