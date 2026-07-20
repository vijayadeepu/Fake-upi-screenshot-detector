import easyocr

# Initialize only once
reader = easyocr.Reader(['en'], gpu=False)

def extract_text(image_path):
    results = reader.readtext(image_path)

    text = []
    for result in results:
        text.append(result[1])

    return text