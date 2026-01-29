from core.head_pose import HeadPoseEstimator

pose = HeadPoseEstimator()

fake_landmarks = [(0, 0, 0)] * 468
fake_landmarks[1] = (0.52, 0.55, 0)
fake_landmarks[33] = (0.45, 0.5, 0)
fake_landmarks[263] = (0.55, 0.5, 0)

pitch, yaw = pose.estimate(fake_landmarks)
print(pitch, yaw)
