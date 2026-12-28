import cv2 as cv

class Window:
    def __init__(self, title="Curiosidades"):
        self.title = title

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