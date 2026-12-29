import sys
import time
from functools import cache

from apps.curiosities.content.deck import ContentDeck
from apps.curiosities.content.loader import ContentError, load_content
from apps.curiosities.state.machine import CardMachine
from apps.curiosities.ui.drawing import draw_marker, compose
from apps.curiosities.ui.panels import render_panel
from apps.shared.detection.aruco import MarkerDetector
from apps.shared.detection.camera import Camera
from apps.shared.utils.paths import CONTENT_JSON, FONTS_DIR, PHOTOS_DIR

FONT_PATH = FONTS_DIR / "Raleway/static/Raleway-Regular.ttf"
KEY_ESC = 27


@cache
def get_deck() -> ContentDeck:
    """Se crea una sola vez, así la baraja se conserva al volver al menú."""
    return ContentDeck(load_content(CONTENT_JSON, PHOTOS_DIR))


def run(window) -> str:
    """Ejecuta la app y devuelve "menu" o "quit"."""
    try:
        deck = get_deck()
    except ContentError as e:
        print(e)
        sys.exit(1)

    detector = MarkerDetector()
    machine = CardMachine()
    panel = None

    with Camera() as camera:
        while True:
            frame = camera.read()
            if frame is None:
                return "menu"

            seen_id, corners = detector.detect_marker(frame)
            active, just_activated = machine.update(seen_id, time.monotonic())

            if just_activated:
                item = deck.draw(active)
                panel = None
                if item is not None:
                    panel = render_panel(
                        item["title"],
                        item["fact"],
                        PHOTOS_DIR / item["photo"],
                        FONT_PATH,
                        (window.size[0] * 38 // 100, window.size[1])
                    )

            if active is None:
                panel = None

            if corners is not None:
                draw_marker(frame, corners)

            key = window.show(compose(frame, panel, window.size))
            
            if key == KEY_ESC:
                return "menu"
            if key == ord("q") or not window.is_open():
                return "quit"