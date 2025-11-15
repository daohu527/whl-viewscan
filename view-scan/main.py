import numpy as np
from utils.camera import Camera
from visualizations.frustum_visualizer import FrustumVisualizer
from visualizations.voxel_visualizer import VoxelVisualizer
from evaluations.overlap_evaluator import OverlapEvaluator
from evaluations.blind_spot_evaluator import BlindSpotEvaluator
from evaluations.coverage_calculator import CoverageCalculator


def main():
    # 定义相机参数
    intrinsic1 = np.array([[1000, 0, 500], [0, 1000, 300], [0, 0, 1]])
    extrinsic1 = np.eye(4)  # 相机1
    camera1 = Camera(intrinsic1, extrinsic1, 60, 45, 1000, 600)

    intrinsic2 = np.array([[1000, 0, 500], [0, 1000, 300], [0, 0, 1]])
    extrinsic2 = np.eye(4)
    extrinsic2[0, 3] = 1  # 相机2平移1米
    camera2 = Camera(intrinsic2, extrinsic2, 60, 45, 1000, 600)

    # 可视化
    frustum_visualizer = FrustumVisualizer(camera1)
    frustum1 = frustum_visualizer.create_frustum(color=(1, 0, 0))

    frustum_visualizer = FrustumVisualizer(camera2)
    frustum2 = frustum_visualizer.create_frustum(color=(0, 1, 0))

    frustum_visualizer.visualize([frustum1, frustum2])

    # 评估重叠与盲区逻辑...
    overlap_evaluator = OverlapEvaluator()
    blind_spot_evaluator = BlindSpotEvaluator()
    coverage_calculator = CoverageCalculator()

    # 其他处理...


if __name__ == "__main__":
    main()
