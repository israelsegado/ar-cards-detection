import sys
import cv2 as cv
import numpy as np

class Camera:
    def __init__(self, index: int=0):
        backend = cv.CAP_DSHOW if sys.platform.startswith("win") else cv.CAP_ANY
        self._cap = cv.VideoCapture(index, backend)
        self._cap.set(cv.CAP_PROP_FRAME_WIDTH, 1280)
        self._cap.set(cv.CAP_PROP_FRAME_HEIGHT, 720)

        if not self._cap.isOpened():
            raise RuntimeError(f"Camera with index {index} could not be opened.")

    def read(self) -> np.ndarray | None:
        success, image = self._cap.read()
        if not success:
            return None
        return image

    def release(self) -> None:
        self._cap.release()

    @property
    def width(self):
        return int(self._cap.get(cv.CAP_PROP_FRAME_WIDTH))

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        self.release()