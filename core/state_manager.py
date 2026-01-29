from core.state import SystemState
import time


class StateManager:
    def __init__(self):
        self.state = SystemState.OFF
        self.last_face_time = time.time()

    def update_face_presence(self, face_detected: bool):
        if face_detected:
            self.last_face_time = time.time()
            if self.state == SystemState.PAUSED:
                self.state = SystemState.OFF
        else:
            if time.time() - self.last_face_time > 0.5:
                self.state = SystemState.PAUSED

    def toggle_mouse(self):
        if self.state == SystemState.ON:
            self.state = SystemState.OFF
        elif self.state == SystemState.OFF:
            self.state = SystemState.ON

    def freeze_cursor(self):
        if self.state == SystemState.ON:
            self.state = SystemState.FROZEN

    def unfreeze_cursor(self):
        if self.state == SystemState.FROZEN:
            self.state = SystemState.ON
