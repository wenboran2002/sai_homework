"""
按键控制模块：负责读取键盘状态，并转换成驱动量和转向量。

说明：
这里保留一个核心 TODO，让学生完成“组合控制”的逻辑。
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
    根据当前按键，计算驱动量和转向量。

    返回：
    - drive_scale
    - steering_scale
    - stop_pressed
    """
    forward_pressed = key_is_pressed(keys, ord("w")) or key_is_pressed(keys, p.B3G_UP_ARROW)
    backward_pressed = key_is_pressed(keys, ord("s")) or key_is_pressed(keys, p.B3G_DOWN_ARROW)
    left_pressed = key_is_pressed(keys, ord("a")) or key_is_pressed(keys, p.B3G_LEFT_ARROW)
    right_pressed = key_is_pressed(keys, ord("d")) or key_is_pressed(keys, p.B3G_RIGHT_ARROW)
    stop_pressed = key_is_pressed(keys, p.B3G_SPACE)

    drive_scale = 0.0
    steering_scale = 0.0

    # TODO 1:
    # 补全下面的组合控制逻辑。
    #
    # 提示：
    # 1. 如果按了前进、没按后退，则 drive_scale = 1.0
    # 2. 如果按了后退、没按前进，则 drive_scale = -1.0
    # 3. 如果按了左转、没按右转，则 steering_scale = 1.0
    # 4. 如果按了右转、没按左转，则 steering_scale = -1.0
    # 5. 如果只按左右、不按上下，可以给一个较小前进速度，例如 0.35

    return drive_scale, steering_scale, stop_pressed
