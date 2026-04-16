"""
场景模块：负责初始化 PyBullet 场景。

这一部分不作为主要作业难点，直接提供完整代码。
学生重点放在“小车控制”和“键盘逻辑”上。
"""

import pybullet as p
import pybullet_data


def connect_gui():
    """
    连接 PyBullet 图形界面。
    """
    return p.connect(p.GUI)


def setup_world():
    """
    设置搜索路径、重力，并加载地面。
    """
    p.setAdditionalSearchPath(pybullet_data.getDataPath())
    p.setGravity(0, 0, -9.8)
    p.loadURDF("plane.urdf")


def setup_camera():
    """
    设置摄像头视角，方便观察小车运动。
    """
    p.resetDebugVisualizerCamera(
        cameraDistance=6,
        cameraYaw=50,
        cameraPitch=-35,
        cameraTargetPosition=[0, 0, 0],
    )
