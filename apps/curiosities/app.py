import time

import cv2 as cv

from apps.curiosities.state.machine import CardMachine
from apps.shared.detection.aruco import MarkerDetector
from apps.shared.detection.camera import Camera


def main():
    detector = MarkerDetector()
    machine = CardMachine()

    with Camera() as camera:
        while True:
            frame = camera.read()
            if frame is None:
                break

            seen_id = detector.detect(frame)
            active, just_activated = machine.update(seen_id, time.monotonic())

            if just_activated:
                print(f"Activated: {active}")

            if active is not None:
                cv.putText(frame, f"ID {active}", (20, 40),
                           cv.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

            cv.imshow("imagen", frame)

            if cv.waitKey(1) & 0xFF == ord('q'):
                break

    cv.destroyAllWindows()