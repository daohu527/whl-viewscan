import numpy as np
import open3d as o3d


class FrustumVisualizer:
    def __init__(self, camera):
        self.camera = camera

    def create_frustum(self, depth=1.0, color=(1, 0, 0)):
        """创建相机的视锥"""
        aspect_ratio = self.camera.width / self.camera.height
        half_width = depth * np.tan(np.radians(self.camera.fov_horizontal / 2))
        half_height = depth * np.tan(np.radians(self.camera.fov_vertical / 2))

        points = np.array(
            [
                [0, 0, 0],  # 相机位置
                [half_width, half_height, depth],  # 右上角
                [-half_width, half_height, depth],  # 左上角
                [-half_width, -half_height, depth],  # 左下角
                [half_width, -half_height, depth],  # 右下角
            ]
        )

        R = self.camera.extrinsic[:3, :3]
        T = self.camera.extrinsic[:3, 3]
        points_world = np.dot(points, R.T) + T

        lines = [[0, 1], [0, 2], [0, 3], [0, 4], [1, 2], [2, 3], [3, 4], [4, 1]]
        line_set = o3d.geometry.LineSet(
            points=o3d.utility.Vector3dVector(points_world),
            lines=o3d.utility.Vector2iVector(lines),
        )
        line_set.paint_uniform_color(color)
        return line_set

    def visualize(self, frustums):
        """可视化一系列的视锥对象"""
        o3d.visualization.draw_geometries(frustums)
