import cv2 as cv
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps

BACKGROUND = (250, 244, 230)
CARD = (255, 253, 248)
TEXT = (50, 40, 35)
ACCENT = (46, 111, 104)

def wrap_text(draw, text, font, max_width) -> list[str]:
    lines = [""]
    for word in text.split():
        candidate = f"{lines[-1]} {word}".strip()
        if draw.textlength(candidate, font=font) <= max_width or not lines[-1]:
            lines[-1] = candidate
        else:
            lines.append(word)
    return lines

def render_panel(title, fact, photo_path, font_path, size) -> np.ndarray:
    width, height = size
    margin = width // 14
    inner = width - 2 * margin

    image = Image.new("RGB", size, BACKGROUND)
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle(
        (margin // 2, margin // 2, width - margin // 2, height - margin // 2),
        radius=margin // 2, fill=CARD,
    )

    with Image.open(photo_path) as source:
        photo = ImageOps.exif_transpose(source).convert("RGB")
    photo = ImageOps.contain(photo, (inner, height * 45 // 100), Image.Resampling.LANCZOS)
    mask = Image.new("L", photo.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, *photo.size), radius=margin // 2, fill=255)
    image.paste(photo, ((width - photo.width) // 2, margin), mask)
    y = margin + photo.height + margin // 2

    font_size = height // 30
    while True:
        title_font = ImageFont.truetype(str(font_path), font_size * 3 // 2)
        fact_font = ImageFont.truetype(str(font_path), font_size)
        title_lines = wrap_text(draw, title, title_font, inner)
        fact_lines = wrap_text(draw, fact, fact_font, inner)
        needed = (len(title_lines) * font_size * 2
                  + len(fact_lines) * font_size * 3 // 2 + font_size)
        if y + needed <= height - margin or font_size <= 12:
            break
        font_size -= 1

    for line in title_lines:
        draw.text((margin, y), line, font=title_font, fill=ACCENT)
        y += font_size * 2
    y += font_size // 2
    for line in fact_lines:
        draw.text((margin, y), line, font=fact_font, fill=TEXT)
        y += font_size * 3 // 2

    return cv.cvtColor(np.array(image), cv.COLOR_RGB2BGR)