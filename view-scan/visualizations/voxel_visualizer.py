import numpy as np
import open3d as o3d
import matplotlib.pyplot as plt


class VoxelVisualizer:
    def __init__(self, voxel_size):
        self.voxel_size = voxel_size

    def create_voxel_grid(self, x_min, x_max, y_min, y_max, z_min, z_max):
        """创建三维体素网格"""
        x, y, z = np.mgrid[
            x_min : x_max : self.voxel_size,
            y_min : y_max : self.voxel_size,
            z_min : z_max : self.voxel_size,
        ]
        return np.vstack((x.flatten(), y.flatten(), z.flatten())).T

    def visualize_voxel_grid(self, voxels, coverage):
        """根据覆盖次数可视化体素网格"""
        max_coverage = np.max(coverage)
        colors = plt.get_cmap("viridis")(coverage / max_coverage)

        point_cloud = o3d.geometry.PointCloud()
        point_cloud.points = o3d.utility.Vector3dVector(voxels)
        point_cloud.colors = o3d.utility.Vector3dVector(colors[:, :3])

        return point_cloud
