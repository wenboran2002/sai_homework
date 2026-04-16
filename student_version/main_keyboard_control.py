"""
学生作业主程序。

运行方式：
python student_version/main_keyboard_control.py
"""

import sys
import time

import pybullet as p

from car import SimpleCar
from controls import compute_motion_from_keys, escape_is_pressed
from scene import connect_gui, setup_camera, setup_world


def main():
    """
    主程序流程：
    1. 连接 GUI
    2. 初始化场景
    3. 创建小车
    4. 循环读取键盘并控制小车
    """
    physics_client = connect_gui()
    if physics_client < 0:
        print("无法打开 PyBullet 图形界面。")
        sys.exit(1)

    setup_world()
    setup_camera()

    car = SimpleCar(start_pos=(0, 0, 0.12), start_yaw=0)

    print("键盘控制说明：")
    print("W / 上方向键：前进")
    print("S / 下方向键：后退")
    print("A / 左方向键：左转")
    print("D / 右方向键：右转")
    print("空格：停止")
    print("ESC 或 Q：退出程序")

    while p.isConnected():
        keys = p.getKeyboardEvents()

        if escape_is_pressed(keys):
            break

        drive_scale, steering_scale, stop_pressed = compute_motion_from_keys(keys)

        # TODO 1:
        # 补全下面的控制逻辑：
        # - 如果按下空格，就调用 car.stop()
        # - 否则调用 car.set_motion(drive_scale, steering_scale)

        p.stepSimulation()
        time.sleep(1.0 / 240.0)

    p.disconnect()


if __name__ == "__main__":
    main()
