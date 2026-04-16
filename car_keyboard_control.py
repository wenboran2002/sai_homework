"""
高中生小车仿真控制作业：键盘控制提高版

说明：
1. 这个版本在简化小车模型的基础上，加入了键盘控制。
2. 学生可以通过按键实时控制小车前进、后退、左转、右转和停止。
3. 该版本适合讲解“事件驱动控制”和“人机交互”。
"""

import argparse
import sys
import time

import pybullet as p
import pybullet_data


class SimpleCar:
    """
    简化小车类。

    为了和基础版保持一致，这里仍然保留五个核心动作函数。
    这样学生会更容易对比“固定流程控制”和“键盘事件控制”的区别。
    """

    def __init__(self, start_pos=(0, 0, 0.1), start_yaw=0):
        # 为了让外观更像真正的小车，这里加载 PyBullet 自带的 racecar.urdf。
        # 但教学上仍然保留“五个动作函数”的简化接口。
        self.drive_velocity = 20.0
        self.steering_angle = 0.5
        self.max_motor_force = 20.0

        self.drive_wheels = [2, 3]
        self.free_wheels = [5, 7]
        self.steering_joints = [4, 6]

        start_orientation = p.getQuaternionFromEuler([0, 0, start_yaw])

        self.car_id = p.loadURDF(
            "racecar/racecar.urdf",
            basePosition=start_pos,
            baseOrientation=start_orientation,
        )

        # racecar 的前轮本身也有自转关节。
        # 如果不把这两个关节从默认电机里释放出来，前轮会像被“刹住”一样，
        # 结果就是车辆走不直、转向效果差。
        for joint_index in self.drive_wheels + self.free_wheels:
            p.setJointMotorControl2(
                self.car_id,
                joint_index,
                controlMode=p.VELOCITY_CONTROL,
                targetVelocity=0,
                force=0,
            )

        for joint_index in self.steering_joints:
            p.setJointMotorControl2(
                self.car_id,
                joint_index,
                controlMode=p.POSITION_CONTROL,
                targetPosition=0,
                force=self.max_motor_force,
            )

        for joint_index in [2, 3, 5, 7]:
            p.changeDynamics(self.car_id, joint_index, lateralFriction=2.0)

    def _get_yaw(self):
        """
        获取小车当前偏航角。
        """
        _, orientation = p.getBasePositionAndOrientation(self.car_id)
        _, _, yaw = p.getEulerFromQuaternion(orientation)
        return yaw

    def _set_drive_velocity(self, target_velocity):
        """
        设置两个后轮的目标转速。
        """
        for joint_index in self.drive_wheels:
            p.setJointMotorControl2(
                self.car_id,
                joint_index,
                controlMode=p.VELOCITY_CONTROL,
                targetVelocity=target_velocity,
                force=self.max_motor_force,
            )

    def _set_steering(self, target_angle):
        """
        设置两个前轮的转向角。
        """
        for joint_index in self.steering_joints:
            p.setJointMotorControl2(
                self.car_id,
                joint_index,
                controlMode=p.POSITION_CONTROL,
                targetPosition=target_angle,
                force=self.max_motor_force,
            )

    def forward(self):
        """
        根据当前朝向向前运动。
        """
        self._set_steering(0.0)
        self._set_drive_velocity(self.drive_velocity)

    def backward(self):
        """
        根据当前朝向向后运动。
        """
        self._set_steering(0.0)
        self._set_drive_velocity(-self.drive_velocity)

    def turn_left(self):
        """
        原地左转。
        """
        self._set_drive_velocity(self.drive_velocity * 0.6)
        self._set_steering(self.steering_angle)

    def turn_right(self):
        """
        原地右转。
        """
        self._set_drive_velocity(self.drive_velocity * 0.6)
        self._set_steering(-self.steering_angle)

    def stop(self):
        """
        停止运动。
        """
        self._set_drive_velocity(0.0)
        self._set_steering(0.0)

    def set_motion(self, drive_scale, steering_scale):
        """
        同时设置“前进/后退速度”和“转向角”。

        参数说明：
        - drive_scale 取值范围建议为 -1 到 1
        - steering_scale 取值范围建议为 -1 到 1
        """
        self._set_drive_velocity(self.drive_velocity * drive_scale)
        self._set_steering(self.steering_angle * steering_scale)


def key_is_pressed(keys, key_code):
    """
    判断某个按键当前是否处于“按下或持续按住”状态。

    PyBullet 中：
    - KEY_IS_DOWN 表示该键当前正被按住
    - KEY_WAS_TRIGGERED 表示该键刚刚被按下

    为了让控制更灵敏，我们两个状态都接受。
    """
    if key_code not in keys:
        return False
    return keys[key_code] & (p.KEY_IS_DOWN | p.KEY_WAS_TRIGGERED)


def escape_is_pressed(keys):
    """
    判断“退出键”是否被按下。

    兼容性说明：
    有些 PyBullet 版本提供 B3G_ESCAPE，有些版本没有。
    因此这里做兼容处理：
    1. 如果当前版本支持 ESC 常量，就检测 ESC
    2. 如果不支持，就退化为检测 Q 键退出
    """
    escape_key = getattr(p, "B3G_ESCAPE", None)
    if escape_key is not None and key_is_pressed(keys, escape_key):
        return True

    return key_is_pressed(keys, ord("q")) or key_is_pressed(keys, ord("Q"))


def parse_args():
    """
    解析命令行参数。

    说明：
    键盘控制必须依赖 GUI 窗口，因此这里只额外提供一个自动退出时间，
    方便在课堂演示或测试时控制运行时长。
    """
    parser = argparse.ArgumentParser(description="简化小车键盘控制演示")
    parser.add_argument(
        "--headless-check",
        action="store_true",
        help="使用无界面模式做一次简短自检，验证脚本和控制逻辑可运行；不进行真正的键盘交互",
    )
    parser.add_argument(
        "--max-seconds",
        type=float,
        default=0,
        help="设置后，程序在指定秒数后自动退出；默认 0 表示不自动退出",
    )
    return parser.parse_args()


def run_for_seconds(seconds, realtime=True):
    """
    让仿真运行指定时间。

    这个函数同时服务于：
    1. GUI 键盘控制版中的逐帧运行
    2. 无界面自检模式中的快速验证
    """
    steps = int(seconds * 240)
    for _ in range(steps):
        p.stepSimulation()
        if realtime:
            time.sleep(1.0 / 240.0)


def run_headless_check():
    """
    无界面自检模式。

    目的不是做键盘交互，而是验证：
    - PyBullet 环境能否正常初始化
    - 小车对象能否正常创建
    - 五个基本控制函数能否正常调用
    """
    physics_client = p.connect(p.DIRECT)
    if physics_client < 0:
        raise RuntimeError("PyBullet 无界面模式连接失败。")

    p.setAdditionalSearchPath(pybullet_data.getDataPath())
    p.setGravity(0, 0, -9.8)
    p.loadURDF("plane.urdf")

    car = SimpleCar(start_pos=(0, 0, 0.12), start_yaw=0)

    car.forward()
    run_for_seconds(0.5, realtime=False)
    car.turn_left()
    run_for_seconds(0.5, realtime=False)
    car.backward()
    run_for_seconds(0.5, realtime=False)
    car.turn_right()
    run_for_seconds(0.5, realtime=False)
    car.stop()
    run_for_seconds(0.2, realtime=False)

    final_pos, final_orn = p.getBasePositionAndOrientation(car.car_id)
    _, _, final_yaw = p.getEulerFromQuaternion(final_orn)

    print(
        "键盘版无界面自检完成：x={:.2f}, y={:.2f}, z={:.2f}, yaw={:.2f}".format(
            final_pos[0], final_pos[1], final_pos[2], final_yaw
        )
    )

    p.disconnect()


def main():
    """
    键盘控制主程序。

    控制规则：
    - W / 上方向键：前进
    - S / 下方向键：后退
    - A / 左方向键：左转
    - D / 右方向键：右转
    - 空格：停止
    - ESC 或 Q：退出
    """
    args = parse_args()

    if args.headless_check:
        run_headless_check()
        return

    physics_client = p.connect(p.GUI)
    if physics_client < 0:
        print("无法打开 PyBullet 图形界面。键盘控制版必须在支持 GUI 的环境中运行。")
        print("如果只是验证环境是否可运行，请运行：python car_keyboard_control.py --headless-check")
        sys.exit(1)

    p.setAdditionalSearchPath(pybullet_data.getDataPath())
    p.setGravity(0, 0, -9.8)

    p.loadURDF("plane.urdf")

    p.resetDebugVisualizerCamera(
        cameraDistance=6,
        cameraYaw=50,
        cameraPitch=-35,
        cameraTargetPosition=[0, 0, 0],
    )

    car = SimpleCar(start_pos=(0, 0, 0.12), start_yaw=0)

    print("键盘控制说明：")
    print("W / 上方向键：前进")
    print("S / 下方向键：后退")
    print("A / 左方向键：左转")
    print("D / 右方向键：右转")
    print("空格：停止")
    print("ESC 或 Q：退出程序")

    start_time = time.time()

    while p.isConnected():
        if args.max_seconds > 0 and (time.time() - start_time) >= args.max_seconds:
            print("达到设定运行时间，程序自动退出。")
            break

        # 获取当前帧的键盘事件
        keys = p.getKeyboardEvents()

        # 先处理退出逻辑
        if escape_is_pressed(keys):
            break

        # 这里把“油门”和“转向”拆开计算。
        # 这样就支持组合操作，例如：
        # - 上 + 右：前进并右转
        # - 下 + 左：后退并左转
        forward_pressed = key_is_pressed(keys, ord("w")) or key_is_pressed(keys, p.B3G_UP_ARROW)
        backward_pressed = key_is_pressed(keys, ord("s")) or key_is_pressed(keys, p.B3G_DOWN_ARROW)
        left_pressed = key_is_pressed(keys, ord("a")) or key_is_pressed(keys, p.B3G_LEFT_ARROW)
        right_pressed = key_is_pressed(keys, ord("d")) or key_is_pressed(keys, p.B3G_RIGHT_ARROW)
        stop_pressed = key_is_pressed(keys, p.B3G_SPACE)

        drive_scale = 0.0
        steering_scale = 0.0

        if forward_pressed and not backward_pressed:
            drive_scale = 1.0
        elif backward_pressed and not forward_pressed:
            drive_scale = -1.0

        if left_pressed and not right_pressed:
            steering_scale = 1.0
        elif right_pressed and not left_pressed:
            steering_scale = -1.0

        if stop_pressed:
            car.stop()
        else:
            # 如果只按左右键、不按前进后退，就让小车低速转弯，
            # 这样更符合“左转/右转”函数的课堂演示直觉。
            if drive_scale == 0.0 and steering_scale != 0.0:
                drive_scale = 0.35

            car.set_motion(drive_scale, steering_scale)

        p.stepSimulation()
        time.sleep(1.0 / 240.0)

    p.disconnect()


if __name__ == "__main__":
    main()
