"""
按键控制模块：负责读取键盘状态，并转换成驱动量和转向量。
"""

import pybullet as p


def key_is_pressed(keys, key_code):
    """
    判断某个按键是否被按下或持续按住。
    """
    if key_code not in keys:
        return False
    return keys[key_code] & (p.KEY_IS_DOWN | p.KEY_WAS_TRIGGERED)


def escape_is_pressed(keys):
    """
    判断退出键是否被按下。
    """
    escape_key = getattr(p, "B3G_ESCAPE", None)
    if escape_key is not None and key_is_pressed(keys, escape_key):
        return True
    return key_is_pressed(keys, ord("q")) or key_is_pressed(keys, ord("Q"))


def compute_motion_from_keys(keys):
    """
    根据按键计算驱动量和转向量。
    """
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

    if drive_scale == 0.0 and steering_scale != 0.0:
        drive_scale = 0.35

    return drive_scale, steering_scale, stop_pressed
