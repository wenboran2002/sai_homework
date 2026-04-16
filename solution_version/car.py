"""
小车模块：负责加载小车，并提供前进、后退、转向、停止等函数。
"""

import pybullet as p


class SimpleCar:
    """
    简化小车类。
    """

    def __init__(self, start_pos=(0, 0, 0.12), start_yaw=0):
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

        # 释放轮子的默认电机，避免前轮被“锁住”。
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
        """
        self._set_drive_velocity(self.drive_velocity * drive_scale)
        self._set_steering(self.steering_angle * steering_scale)
