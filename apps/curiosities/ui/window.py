import cv2 as cv


class Window:
    def __init__(self, title="Curiosidades"):
        self.title = title

    def show(self, frame):
        cv.imshow(self.title, frame)
        return cv.waitKey(1) & 0xFF

    def close(self):
        cv.destroyAllWindows()