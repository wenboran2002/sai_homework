"""
高中生小车仿真控制作业：固定路线自动演示版

作者说明：
1. 本示例使用 PyBullet 作为物理仿真环境。
2. 小车采用“简化底盘模型”，只用一个长方体表示，不做复杂轮子动力学。
3. 通过设置底盘的线速度和角速度，实现前进、后退、左转、右转、停止。
4. 适合高中阶段作为“机器人控制/仿真入门”示例。
"""

import argparse
import time

import pybullet as p
import pybullet_data


class SimpleCar:
    """
    简化小车类。

    这个类专门用来封装小车的创建与控制逻辑。
    为了方便教学，我们把控制动作简化成五个最常用的函数：
    - forward()  前进
    - backward() 后退
    - turn_left() 左转
    - turn_right() 右转
    - stop() 停止
    """

    def __init__(self, start_pos=(0, 0, 0.1), start_yaw=0):
        """
        初始化小车。

        参数说明：
        - start_pos：小车初始位置，格式为 (x, y, z)
        - start_yaw：小车初始朝向角，单位是弧度
        """
        # 为了让小车看起来更真实，这里直接加载 PyBullet 自带的 racecar.urdf。
        # 但控制思想仍然保持“教学简化版”：
        # - 前进/后退：控制后轮转速
        # - 左转/右转：控制前轮转向角
        # - 停止：车轮停转、方向回正
        self.drive_velocity = 18.0
        self.steering_angle = 0.5
        self.max_motor_force = 20.0

        # racecar.urdf 的关键关节编号：
        # 2, 3 为后轮驱动；4, 6 为前轮转向
        self.drive_wheels = [2, 3]
        self.free_wheels = [5, 7]
        self.steering_joints = [4, 6]

        start_orientation = p.getQuaternionFromEuler([0, 0, start_yaw])

        self.car_id = p.loadURDF(
            "racecar/racecar.urdf",
            basePosition=start_pos,
            baseOrientation=start_orientation,
        )

        # 先关闭轮子上的默认电机，避免和我们后面的控制命令冲突。
        # 特别是前轮自转关节，如果不释放，车辆会明显跑偏并且不容易转向。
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

        # 给轮胎设置较大的侧向摩擦，让轮式运动更稳定。
        for joint_index in [2, 3, 5, 7]:
            p.changeDynamics(self.car_id, joint_index, lateralFriction=2.0)

    def _get_yaw(self):
        """
        读取当前小车的偏航角 yaw。

        yaw 表示小车在水平面上的朝向。
        比如：
        - yaw = 0，代表朝向 x 轴正方向
        - yaw = pi/2，代表朝向 y 轴正方向
        """
        _, orientation = p.getBasePositionAndOrientation(self.car_id)
        _, _, yaw = p.getEulerFromQuaternion(orientation)
        return yaw

    def _set_drive_velocity(self, target_velocity):
        """
        给两个后轮设置相同的目标转速。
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
        给两个前轮设置相同的目标转向角。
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
        小车前进。

        实现思路：
        1. 让前轮保持回正
        2. 给后轮一个正向转速
        """
        self._set_steering(0.0)
        self._set_drive_velocity(self.drive_velocity)

    def backward(self):
        """
        小车后退。

        后退与前进原理相同，只是后轮转速方向相反。
        """
        self._set_steering(0.0)
        self._set_drive_velocity(-self.drive_velocity)

    def turn_left(self):
        """
        小车左转。

        这里采用教学简化做法：
        直接给前轮一个固定左转角，同时让后轮慢速向前转动。
        """
        self._set_drive_velocity(self.drive_velocity * 0.6)
        self._set_steering(self.steering_angle)

    def turn_right(self):
        """
        小车右转。

        与左转类似，只是前轮转向角改为右转。
        """
        self._set_drive_velocity(self.drive_velocity * 0.6)
        self._set_steering(-self.steering_angle)

    def stop(self):
        """
        小车停止。

        后轮停止转动，同时把前轮回正。
        """
        self._set_drive_velocity(0.0)
        self._set_steering(0.0)

    def set_motion(self, drive_scale, steering_scale):
        """
        同时设置驱动速度和转向角。
        """
        self._set_drive_velocity(self.drive_velocity * drive_scale)
        self._set_steering(self.steering_angle * steering_scale)


def run_for_seconds(seconds, realtime=True):
    """
    让仿真连续运行若干秒。

    PyBullet 默认常用步长是 1/240 秒。
    这里我们在每一步都执行一次物理仿真。
    如果 realtime=True，就额外做一点延时，方便人眼观察；
    如果 realtime=False，就用“无界面快速模式”直接跑完。
    """
    steps = int(seconds * 240)
    for _ in range(steps):
        p.stepSimulation()
        if realtime:
            time.sleep(1.0 / 240.0)


def parse_args():
    """
    解析命令行参数。

    这样做的好处是：
    1. 平时上课演示时，直接运行脚本即可打开 GUI
    2. 验证环境是否跑通时，可以使用 --headless 无界面运行
    """
    parser = argparse.ArgumentParser(description="简化小车固定路线演示")
    parser.add_argument(
        "--headless",
        action="store_true",
        help="使用无界面模式运行，适合在终端或自动测试环境中验证脚本是否可运行",
    )
    return parser.parse_args()


def main():
    """
    主程序：
    1. 连接 PyBullet 图形界面
    2. 创建地面
    3. 创建简化小车
    4. 按固定路线执行动作
    """
    args = parse_args()
    connection_mode = p.DIRECT if args.headless else p.GUI
    physics_client = p.connect(connection_mode)

    if physics_client < 0:
        raise RuntimeError("PyBullet 连接失败，请检查图形界面或运行参数。")

    p.setAdditionalSearchPath(pybullet_data.getDataPath())

    # 设置重力，让物体表现得更接近真实情况
    p.setGravity(0, 0, -9.8)

    # 加载地面
    p.loadURDF("plane.urdf")

    # 设置摄像头，让观察角度更适合课堂演示
    if not args.headless:
        p.resetDebugVisualizerCamera(
            cameraDistance=6,
            cameraYaw=45,
            cameraPitch=-35,
            cameraTargetPosition=[1.5, 1.5, 0],
        )

    # 创建小车，初始位置在地面上方一点点，防止与地面重叠
    car = SimpleCar(start_pos=(0, 0, 0.12), start_yaw=0)

    # 先静止一会儿，让同学看清楚初始状态
    car.stop()
    run_for_seconds(1.0, realtime=not args.headless)

    # 固定路线演示：
    # 设计思路：
    # 前进 -> 左转 -> 前进 -> 右转 -> 后退 -> 停止
    # 这样可以把五个控制函数全部演示一遍。

    print("步骤1：前进 2 秒")
    car.forward()
    run_for_seconds(2.0, realtime=not args.headless)

    print("步骤2：左转 1.5 秒")
    car.turn_left()
    run_for_seconds(1.5, realtime=not args.headless)

    print("步骤3：前进 2 秒")
    car.forward()
    run_for_seconds(2.0, realtime=not args.headless)

    print("步骤4：右转 1.5 秒")
    car.turn_right()
    run_for_seconds(1.5, realtime=not args.headless)

    print("步骤5：后退 1.5 秒")
    car.backward()
    run_for_seconds(1.5, realtime=not args.headless)

    print("步骤6：停止")
    car.stop()
    run_for_seconds(2.0, realtime=not args.headless)

    final_pos, final_orn = p.getBasePositionAndOrientation(car.car_id)
    _, _, final_yaw = p.getEulerFromQuaternion(final_orn)

    print(
        "最终位置：x={:.2f}, y={:.2f}, z={:.2f}；最终朝向 yaw={:.2f} 弧度".format(
            final_pos[0], final_pos[1], final_pos[2], final_yaw
        )
    )

    if args.headless:
        print("无界面验证运行完成。")
        p.disconnect()
        return

    print("演示结束，关闭窗口即可退出。")

    # 保持窗口，方便观察最终位置
    while p.isConnected():
        p.stepSimulation()
        time.sleep(1.0 / 240.0)


if __name__ == "__main__":
    main()
