import cv2 as cv
import sys
import numpy as np

from apps.shared.utils.screen import screen_size

class Window:
    def __init__(self, title="Curiosidades"):
        self.title = title
        self.size = screen_size()

        flags = cv.WINDOW_NORMAL | cv.WINDOW_KEEPRATIO | cv.WINDOW_GUI_NORMAL
        cv.namedWindow(self.title, flags)
        self._maximize()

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

    def _maximize(self) -> None:
        width, height = self.size
        if sys.platform != "win32":
            self.size = (width, height - 70)
            cv.resizeWindow(self.title, *self.size)
            return

        import ctypes
        from ctypes import wintypes

        cv.imshow(self.title, np.zeros((height, width, 3), np.uint8))
        cv.waitKey(1)

        user32 = ctypes.windll.user32
        user32.FindWindowW.restype = wintypes.HWND
        hwnd = user32.FindWindowW(None, self.title)
        user32.ShowWindow(wintypes.HWND(hwnd), 3)  # 3 = maximizar
        cv.waitKey(100)

        rect = wintypes.RECT()
        user32.GetClientRect(wintypes.HWND(hwnd), ctypes.byref(rect))
        self.size = (rect.right, rect.bottom)