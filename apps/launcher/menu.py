import cv2 as cv
import numpy as np
from PIL import Image, ImageDraw, ImageFont

from apps.launcher.layout import compute_layout, tile_at
from apps.launcher.registry import APPS
from apps.shared.utils.paths import FONTS_DIR

BASE_HEIGHT = 720
BACKGROUND = (250, 244, 230)
TEXT = (50, 40, 35)
FONT_PATH = FONTS_DIR / "Raleway/static/Raleway-Regular.ttf"


def load_font(size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(FONT_PATH), size)


def wrap(draw, text, font, max_width) -> list[str]:
    lines = [""]
    for word in text.split():
        candidate = f"{lines[-1]} {word}".strip()
        if draw.textlength(candidate, font=font) <= max_width or not lines[-1]:
            lines[-1] = candidate
        else:
            lines.append(word)
    return lines


def render_menu(tiles, size, scale, hovered=None) -> np.ndarray:
    width, height = size
    image = Image.new("RGB", size, BACKGROUND)
    draw = ImageDraw.Draw(image)

    draw.text((width // 2, round(30 * scale)), "Elige una app",
              font=load_font(round(36 * scale)), fill=TEXT, anchor="mm")

    for index, (app, (x, y, side)) in enumerate(zip(APPS, tiles)):
        cx = x + side // 2
        title_font = load_font(side // 10)
        text_font = load_font(side // 16)

        draw.rounded_rectangle(
            (x, y, x + side, y + side),
            radius=side // 12,
            fill=app.color,
            outline=TEXT if index == hovered else None,
            width=side // 36,
        )
        app.icon(draw, cx, y + side * 3 // 10, side // 3)
        draw.text((cx, y + side * 58 // 100), app.title,
                  font=title_font, fill="white", anchor="mm")

        lines = wrap(draw, app.description, text_font, side * 86 // 100)
        for i, line in enumerate(lines):
            line_y = y + side * 72 // 100 + i * side // 12
            draw.text((cx, line_y), line, font=text_font, fill="white", anchor="mm")

    draw.text((width // 2, height - round(25 * scale)), "Pulsa Esc para salir",
              font=load_font(round(20 * scale)), fill=TEXT, anchor="mm")

    return cv.cvtColor(np.array(image), cv.COLOR_RGB2BGR)


def run_menu(window) -> None:
    width, height = window.size
    scale = height / BASE_HEIGHT
    base = compute_layout(len(APPS), round(width / scale), BASE_HEIGHT)
    tiles = [tuple(round(v * scale) for v in tile) for tile in base]
    frames = {
        i: render_menu(tiles, window.size, scale, i)
        for i in [None, *range(len(tiles))]
    }
    mouse = {"hovered": None, "clicked": None}

    def on_mouse(event, x, y, flags, param):
        mouse["hovered"] = tile_at(tiles, x, y)
        if event == cv.EVENT_LBUTTONUP:
            mouse["clicked"] = mouse["hovered"]

    window.show(frames[None])  # la ventana debe existir antes del callback
    window.set_mouse_callback(on_mouse)

    while True:
        key = window.show(frames[mouse["hovered"]])
        if key in (27, ord("q")) or not window.is_open():
            return

        selected = mouse["clicked"]
        if ord("1") <= key < ord("1") + len(APPS):
            selected = key - ord("1")

        if selected is not None:
            if APPS[selected].run(window) == "quit":
                return
            mouse.update(hovered=None, clicked=None)