import cv2 as cv

class MarkerDetector:
    def __init__(self, dictionary=cv.aruco.DICT_4X4_100):
        aruco_dict = cv.aruco.getPredefinedDictionary(dictionary)
        self.detector = cv.aruco.ArucoDetector(aruco_dict)

    def detect(self, frame):
        corners, ids, rejected = self.detector.detectMarkers(frame)

        if ids is None or len(ids) == 0:
            return None

        best = max(range(len(corners)), key=lambda i: cv.contourArea(corners[i]))
        return int(ids.flatten()[best])