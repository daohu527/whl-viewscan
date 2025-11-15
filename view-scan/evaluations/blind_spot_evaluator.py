import numpy as np


class BlindSpotEvaluator:
    def __init__(self):
        pass

    def compute_blind_spots(self, voxels, coverage):
        """返回未被任何相机覆盖的体素"""
        return voxels[np.where(coverage == 0)]
