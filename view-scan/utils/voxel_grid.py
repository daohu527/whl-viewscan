import numpy as np


class VoxelGrid:
    def __init__(self, voxel_size):
        self.voxel_size = voxel_size

    def create_grid(self, bounds):
        """根据边界创建体素网格"""
        x_min, x_max, y_min, y_max, z_min, z_max = bounds
        x = np.arange(x_min, x_max, self.voxel_size)
        y = np.arange(y_min, y_max, self.voxel_size)
        z = np.arange(z_min, z_max, self.voxel_size)
        return np.meshgrid(x, y, z)
