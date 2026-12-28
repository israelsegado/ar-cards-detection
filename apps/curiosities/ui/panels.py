import cv2 as cv
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps

def wrap_text(text, font, max_width):
    lines = []
    current = ""
    for word in text.split():
        candidate = f"{current} {word}".strip()

        if font.getlength(candidate) <= max_width:
            current = candidate
        else:
            if current:
                lines.append(current)
            current = word

    if current:
        lines.append(current)
    return lines

def render_panel(title, fact, photo_path, font_path, size=(400, 560)):
    canvas = Image.new("RGB", size, color="white")

    open_photo = Image.open(photo_path)
    fixed_photo = ImageOps.exif_transpose(open_photo)
    image_rgb = fixed_photo.convert("RGB")

    width, height = size
    photo_size = (width, height // 2)
    fitted_image = ImageOps.fit(image_rgb, size=photo_size)
    canvas.paste(fitted_image, box=(0, 0))

    title_font = ImageFont.truetype(font_path, 20)
    body_font = ImageFont.truetype(font_path, 15)

    draw = ImageDraw.Draw(canvas)
    y = height // 2 + 20
    draw.text((20, y), title, font=title_font, fill="black")
    y += 40

    for line in wrap_text(fact, body_font, width - 40):
        draw.text((20, y), line, font=body_font, fill="black")
        y += 22

    return cv.cvtColor(np.array(canvas), cv.COLOR_RGB2BGR)