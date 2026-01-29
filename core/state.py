from enum import Enum, auto


class SystemState(Enum):
    OFF = auto()       # Mouse control disabled
    ON = auto()        # Mouse control enabled
    FROZEN = auto()    # Cursor frozen
    PAUSED = auto()    # Face lost / system paused
