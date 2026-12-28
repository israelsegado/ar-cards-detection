import cv2 as cv
import numpy as np
from PIL import Image, ImageDraw, ImageFont

from apps.launcher.layout import compute_layout
from apps.launcher.registry import APPS
from apps.shared.utils.paths import FONTS_DIR

WIDTH, HEIGHT = 1280, 720
BACKGROUND = (250, 244, 230)
TEXT = (50, 40, 35)
FONT_PATH = FONTS_DIR / "Raleway/static/Raleway-Regular.ttf"

def wrap(draw, text, font, max_width) -> list[str]:
    lines = [""]
    for word in text.split():
        candidate = f"{lines[-1]} {word}".strip()
        if draw.textlength(candidate, font=font) <= max_width or not lines[-1]:
            lines[-1] = candidate
        else:
            lines.append(word)
    return lines

def render_menu(tiles) -> np.ndarray:
    image = Image.new("RGB", (WIDTH, HEIGHT), BACKGROUND)
    draw = ImageDraw.Draw(image)
    header = ImageFont.truetype(str(FONT_PATH), 36)
    draw.text((WIDTH // 2, 30), "Elige una app", font=header, fill=TEXT, anchor="mm")

    for app, (x, y, side) in zip(APPS, tiles):
        cx = x + side // 2
        title_font = ImageFont.truetype(str(FONT_PATH), side // 10)
        text_font = ImageFont.truetype(str(FONT_PATH), side // 16)

        draw.rounded_rectangle((x, y, x + side, y + side), radius=24, fill=app.color)
        app.icon(draw, cx, y + side * 3 // 10, side // 3)
        draw.text((cx, y + side * 58 // 100), app.title, font=title_font, fill="white", anchor="mm")

        lines = wrap(draw, app.description, text_font, side - 40)
        for i, line in enumerate(lines):
            line_y = y + side * 72 // 100 + i * side // 12
            draw.text((cx, line_y), line, font=text_font, fill="white", anchor="mm")

    return cv.cvtColor(np.array(image), cv.COLOR_RGB2BGR)

def run_menu(window) -> None:
    frame = render_menu(compute_layout(len(APPS), WIDTH, HEIGHT))
    while True:
        key = window.show(frame)
        if key in (27, ord("q")) or not window.is_open():
            return