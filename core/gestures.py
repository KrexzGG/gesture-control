from enum import Enum, auto


class Gesture(Enum):
    NONE = auto()
    HEAD_MOVE = auto()
    HEAD_NOD = auto()
    HEAD_SHAKE = auto()
    LEFT_BLINK = auto()
    RIGHT_BLINK = auto()
    DOUBLE_BLINK = auto()
