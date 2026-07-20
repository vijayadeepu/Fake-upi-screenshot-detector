from PIL import Image, ImageChops, ImageEnhance
import os
import tempfile

def ela_score(image_path):

    original = Image.open(image_path).convert("RGB")

    temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".jpg")

    original.save(temp_file.name, "JPEG", quality=90)

    recompressed = Image.open(temp_file.name)

    diff = ImageChops.difference(original, recompressed)

    extrema = diff.getextrema()

    max_diff = max([e[1] for e in extrema])

    if max_diff == 0:
        max_diff = 1

    scale = 255 / max_diff

    diff = ImageEnhance.Brightness(diff).enhance(scale)

    score = diff.convert("L").getbbox()

    os.remove(temp_file.name)

    if score:
        return max_diff

    return 0