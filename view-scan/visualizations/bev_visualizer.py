import numpy as np
import matplotlib.pyplot as plt


class BEVVisualizer:
    def visualize_bev(self, cams_projections, size=(100, 100)):
        """可视化BEV投影区域"""
        fig, ax = plt.subplots(figsize=(8, 8))
        for proj in cams_projections:
            ax.fill(proj[:, 0], proj[:, 1], alpha=0.4)  # 投影区域
        ax.set_xlim(-size[0] // 2, size[0] // 2)
        ax.set_ylim(-size[1] // 2, size[1] // 2)
        ax.set_title("BEV Visualization")
        ax.set_xlabel("X-axis")
        ax.set_ylabel("Y-axis")
        plt.show()
