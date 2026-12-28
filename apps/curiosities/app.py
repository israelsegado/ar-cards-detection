import sys
import time

from apps.curiosities.content.deck import ContentDeck
from apps.curiosities.content.loader import ContentError, load_content
from apps.curiosities.state.machine import CardMachine
from apps.curiosities.ui.drawing import draw_marker, overlay_panel
from apps.curiosities.ui.panels import render_panel
from apps.curiosities.ui.window import Window
from apps.shared.detection.aruco import MarkerDetector
from apps.shared.detection.camera import Camera
from apps.shared.utils.paths import CONTENT_JSON, FONTS_DIR, PHOTOS_DIR

FONT_PATH = FONTS_DIR / "Raleway/static/Raleway-Regular.ttf"

def main():
    try:
        content = load_content(CONTENT_JSON, PHOTOS_DIR)
    except ContentError as e:
        print(e)
        sys.exit(1)

    deck = ContentDeck(content)
    detector = MarkerDetector()
    machine = CardMachine()
    window = Window()
    panel = None

    try:
        with Camera() as camera:
            while True:
                frame = camera.read()
                if frame is None:
                    break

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
                        )

                if active is None:
                    panel = None

                if corners is not None:
                    draw_marker(frame, corners)

                if panel is not None:
                    overlay_panel(frame, panel)

                if window.show(frame) in (ord("q"), 27):
                    break
    finally:
        window.close()

if __name__ == "__main__":
    main()