from enum import Flag, auto


class Inputs(Flag):
    NONE = 0
    FORWARD = auto()
    BACKWARD = auto()
    LEFT = auto()
    RIGHT = auto()
