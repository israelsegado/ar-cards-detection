import cv2 as cv

class MarkerDetector:
    def __init__(self, dictionary=cv.aruco.DICT_4X4_100):
        aruco_dict = cv.aruco.getPredefinedDictionary(dictionary)
        self.detector = cv.aruco.ArucoDetector(aruco_dict)

    def detect_marker(self, frame):
        corners, ids, _ = self.detector.detectMarkers(frame)

        if ids is None or len(ids) == 0:
            return None, None

        best = max(range(len(corners)), key=lambda i: cv.contourArea(corners[i]))
        return int(ids.flatten()[best]), corners[best]

    def detect(self, frame):
        return self.detect_marker(frame)[0]

    def detect_all(self, frame):
        corners, ids, _ = self.detector.detectMarkers(frame)
        if ids is None:
            return []
        return [(int(i), c.reshape(4, 2))
                for i, c in zip(ids.flatten(), corners)]