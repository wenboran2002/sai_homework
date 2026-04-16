# 高中生小车仿真控制作业（Python + PyBullet）

这个目录现在包含一套更适合教学和布置作业的材料。

主要文件如下：

- `assignment_requirements.md`：作业要求
- `lecture_notes.md`：课堂讲义
- `student_version/`：学生骨架版，带 `TODO`
- `solution_version/`：教师答案版
- `car_keyboard_control.py`：当前保留的单文件参考实现

## 推荐使用方式

课堂讲解建议优先使用：

- `solution_version/main_keyboard_control.py`

给学生布置作业建议使用：

- `student_version/main_keyboard_control.py`

## 运行前准备

先安装依赖：

```bash
pip install pybullet
```

## 运行方法

运行答案版：

```bash
python solution_version/main_keyboard_control.py
```

运行学生版：

```bash
python student_version/main_keyboard_control.py
```

## 键盘控制说明

提高版中可以使用以下按键：

- `W` 或 `上方向键`：前进
- `S` 或 `下方向键`：后退
- `A` 或 `左方向键`：左转
- `D` 或 `右方向键`：右转
- `空格`：停止
- `ESC`：退出程序

## 教学说明

这个作业故意做了简化：

- 小车只用“底盘盒子”表示
- 小车外观使用现成 URDF 模型
- 前进和后退通过设置后轮转速实现
- 左转和右转通过设置前轮转向角实现
- 不模拟真实汽车转向机构
- 不模拟轮胎摩擦、悬架和电机

这样做的目的，是让学生先理解：

- 仿真环境的基本搭建
- 物体的创建与控制
- 线速度与角速度的区别
- 固定流程控制
- 键盘交互控制

如果后续需要，我还可以继续把它扩展成：

- 带轮子的可视化小车
- 按路径点自动巡线
- PID 控制版
- 带障碍物避障版
