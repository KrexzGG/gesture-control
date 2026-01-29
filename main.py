import cv2

from core.camera import Camera
from core.face_detector import FaceDetector
from core.head_pose import HeadPoseEstimator
from utils.fps import FPSCounter


def main():
    camera = Camera()
    face_detector = FaceDetector()
    head_pose = HeadPoseEstimator()
    fps = FPSCounter()

    # -----------------------------
    # Fake cursor initial position
    # -----------------------------
    cursor_x = None
    cursor_y = None
    warmup_frames = 0
    neutral_pitch = None
    neutral_yaw = None

    while True:
        frame = camera.read()   
        if frame is None:
            break
        
        frame = cv2.flip(frame, 1)

        if cursor_x is None or cursor_y is None:
            h, w = frame.shape[:2]
            cursor_x = w // 2
            cursor_y = h // 2
            warmup_frames = 10 

        result = face_detector.process(frame)

        # -----------------------------
        # HEAD POSE → FAKE CURSOR
        # -----------------------------
        if result.multi_face_landmarks:
            landmarks = result.multi_face_landmarks[0].landmark

            pitch, yaw = head_pose.estimate(landmarks)
            if neutral_pitch is None and neutral_yaw is None:
                neutral_pitch = pitch
                neutral_yaw = yaw
                continue 

            # Sensitivity
            SENS_X = 1000
            SENS_Y = 1000

            rel_yaw = yaw - neutral_yaw
            rel_pitch = pitch - neutral_pitch

            dx = int(rel_yaw * SENS_X)
            dy = int(-rel_pitch * SENS_Y)


            if warmup_frames > 0:
                warmup_frames -= 1
            else:
                cursor_x += dx
                cursor_y += dy


            # Clamp inside window
            h, w = frame.shape[:2]
            cursor_x = max(0, min(cursor_x, w - 1))
            cursor_y = max(0, min(cursor_y, h - 1))


        # Draw fake cursor
        cv2.circle(frame, (cursor_x, cursor_y), 10, (255, 255, 255), -1)

        # -----------------------------
        # DRAW FACE MESH
        # -----------------------------
        face_detector.draw(frame, result)

        # -----------------------------
        # FPS
        # -----------------------------
        current_fps = fps.tick()
        cv2.putText(
            frame,
            f"FPS: {current_fps}",
            (10, 30),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )

        cv2.imshow("Face Mesh Baseline", frame)

        if cv2.waitKey(1) & 0xFF == 27:
            break

    camera.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
