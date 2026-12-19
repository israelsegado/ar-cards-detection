import sys
import cv2 as cv

class Camera():
    def __init__(self, index: int=0):
        backend = cv.CAP_DSHOW if sys.platform.startswith("win") else cv.CAP_ANY
        self._cap = cv.VideoCapture(index, backend)

        if not self._cap.isOpened():
            raise RuntimeError(f"Camera with index {index} could not be opened.")

    def read(self):
        success, image = self._cap.read()
        if not success:
            raise RuntimeError(f"Image reading thrown an error.")
