import cv2 as cv

from apps.shared.utils.screen import screen_size

class Window:
    def __init__(self, title="Curiosidades"):
        self.title = title
        self.size = screen_size()

        flags = cv.WINDOW_NORMAL | cv.WINDOW_KEEPRATIO | cv.WINDOW_GUI_NORMAL
        cv.namedWindow(self.title, flags)
        cv.setWindowProperty(
            self.title, cv.WND_PROP_FULLSCREEN, cv.WINDOW_FULLSCREEN
        )

    def show(self, frame):
        cv.imshow(self.title, frame)
        return cv.waitKey(1) & 0xFF

    def close(self):
        cv.destroyAllWindows()

    def is_open(self) -> bool:
        try:
            return cv.getWindowProperty(self.title, cv.WND_PROP_VISIBLE) >= 1
        except cv.error:
            return False

    def set_mouse_callback(self, callback) -> None:
        cv.setMouseCallback(self.title, callback)