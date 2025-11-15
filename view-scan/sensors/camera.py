import numpy as np


class Camera:
    def __init__(
        self, intrinsic, extrinsic, fov_horizontal, fov_vertical, width, height
    ):
        self.intrinsic = intrinsic
        self.extrinsic = extrinsic
        self.fov_horizontal = fov_horizontal
        self.fov_vertical = fov_vertical
        self.width = width
        self.height = height
