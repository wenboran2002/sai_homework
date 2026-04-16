"""
小车模块：负责加载小车，并提供前进、后退、转向、停止等函数。

说明：
本文件只保留少量关键 TODO，避免作业过难。
学生主要理解：
1. 哪些关节负责驱动
2. 哪些关节负责转向
3. 如何把速度和转向组合起来
"""

import pybullet as p


class SimpleCar:
    """
    简化小车类。
    """

    def __init__(self, start_pos=(0, 0, 0.12), start_yaw=0):
        # 小车的基本参数直接给出，学生不需要从零摸索。
        self.drive_velocity = 20.0
        self.steering_angle = 0.5
        self.max_motor_force = 20.0

        # TODO 1:
        # 填写关节编号。
        # 提示：
        # - 后轮驱动关节是 2, 3
        # - 前轮自由滚动关节是 5, 7
        # - 前轮转向关节是 4, 6
        self.drive_wheels = []
        self.free_wheels = []
        self.steering_joints = []

        start_orientation = p.getQuaternionFromEuler([0, 0, start_yaw])

        self.car_id = p.loadURDF(
            "racecar/racecar.urdf",
            basePosition=start_pos,
            baseOrientation=start_orientation,
        )

        # 释放轮子的默认电机，避免前轮被锁住。
        for joint_index in self.drive_wheels + self.free_wheels:
            p.setJointMotorControl2(
                self.car_id,
                joint_index,
                controlMode=p.VELOCITY_CONTROL,
                targetVelocity=0,
                force=0,
            )

        # 转向关节使用位置控制，让前轮能够转角。
        for joint_index in self.steering_joints:
            p.setJointMotorControl2(
                self.car_id,
                joint_index,
                controlMode=p.POSITION_CONTROL,
                targetPosition=0,
                force=self.max_motor_force,
            )

        # 设置轮胎摩擦，提升稳定性。
        for joint_index in [2, 3, 5, 7]:
            p.changeDynamics(self.car_id, joint_index, lateralFriction=2.0)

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
        # TODO 2:
        # 参考 _set_drive_velocity() 的写法，
        # 遍历 steering_joints，用 POSITION_CONTROL 设置 target_angle。
        for joint_index in self.steering_joints:
            p.setJointMotorControl2(
                self.car_id,
                joint_index,
                controlMode=None,
                targetPosition=0,
                force=0,
            )

    def forward(self):
        """
        前进：方向回正，后轮正转。
        """
        self._set_steering(0.0)
        self._set_drive_velocity(self.drive_velocity)

    def backward(self):
        """
        后退：方向回正，后轮反转。
        """
        self._set_steering(0.0)
        self._set_drive_velocity(-self.drive_velocity)

    def turn_left(self):
        """
        左转：给一个左转角，并给一个较小前进速度。
        """
        self._set_drive_velocity(self.drive_velocity * 0.6)
        self._set_steering(self.steering_angle)

    def turn_right(self):
        """
        右转：给一个右转角，并给一个较小前进速度。
        """
        self._set_drive_velocity(self.drive_velocity * 0.6)
        self._set_steering(-self.steering_angle)

    def stop(self):
        """
        停止：车轮停转，方向回正。
        """
        self._set_drive_velocity(0.0)
        self._set_steering(0.0)

    def set_motion(self, drive_scale, steering_scale):
        """
        同时设置前进/后退和转向。

        drive_scale:
        - 1.0 表示前进
        - -1.0 表示后退
        - 0.0 表示不前进不后退

        steering_scale:
        - 1.0 表示左转
        - -1.0 表示右转
        - 0.0 表示回正
        """
        # TODO 3:
        # 用下面两个量完成“组合控制”：
        # - 后轮速度 = self.drive_velocity * drive_scale
        # - 前轮转向角 = self.steering_angle * steering_scale
        # 提示：分别调用 _set_drive_velocity() 和 _set_steering()
        pass
