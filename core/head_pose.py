class HeadPoseEstimator:
    """
    Estimates head pitch and yaw using facial landmarks.
    Uses nose and eye center as reference points.
    """

    def estimate(self, landmarks):
        """
        landmarks: list of MediaPipe NormalizedLandmark
        returns: (pitch, yaw)
        """

        # Indices (MediaPipe Face Mesh)
        NOSE_IDX = 1
        LEFT_EYE_IDX = 33
        RIGHT_EYE_IDX = 263

        nose = landmarks[NOSE_IDX]
        left_eye = landmarks[LEFT_EYE_IDX]
        right_eye = landmarks[RIGHT_EYE_IDX]

        # Convert to numeric coordinates
        nose_x, nose_y = nose.x, nose.y
        left_x, left_y = left_eye.x, left_eye.y
        right_x, right_y = right_eye.x, right_eye.y

        # Eye center
        eye_center_x = (left_x + right_x) / 2
        eye_center_y = (left_y + right_y) / 2

        # Yaw: left/right movement
        yaw = nose_x - eye_center_x

        # Pitch: up/down movement
        pitch = eye_center_y - nose_y

        return pitch, yaw
