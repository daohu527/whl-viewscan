import numpy as np


class CoverageCalculator:
    def __init__(self):
        pass

    def calculate_coverage(self, coverage):
        """计算总体覆盖率"""
        total_voxels = coverage.shape[0]
        covered_voxels = np.sum(coverage > 0)
        return covered_voxels / total_voxels * 100  # 返回覆盖率百分比
