# 高中生 PyBullet 小车键盘控制作业要求

## 一、作业主题

使用 `Python + PyBullet` 完成一个“小车键盘控制仿真”程序。

本作业采用教学简化方案：

- 小车模型使用 `PyBullet` 自带的 `racecar/racecar.urdf`
- 不要求研究复杂轮胎动力学
- 重点学习“仿真环境搭建”“模块拆分”“函数封装”“键盘事件控制”

## 二、作业目标

学生需要完成一个可以通过键盘控制的小车仿真程序，至少实现以下功能：

- 能正常打开 PyBullet 图形界面
- 能加载地面和小车模型
- 能通过键盘控制小车前进、后退、左转、右转、停止
- 支持组合控制，例如“前进并右转”
- 代码中有清晰中文注释

## 三、提交内容

需要提交代码，并且程序运行后达到控制要求即可。

也就是说，验收重点只有一条：

- 小车能够按要求完成前进、后退、左转、右转、停止，并支持组合控制

## 四、目录说明

本作业提供两套代码：

- `student_version/`：学生作业骨架版，包含 `TODO`
- `solution_version/`：教师参考答案版

学生应优先完成 `student_version/` 中的内容。

## 五、学生需要完成的核心任务

本作业不要求学生从零写完整个程序。

已经提供了大部分代码框架，学生只需要补全少量关键位置。

建议只完成下面 5 个小任务：

### 任务 0：自己配置 conda 环境

学生需要自己完成环境配置。可以用自己的conda环境。

建议步骤：

```bash
conda create -n car python=3.10
conda activate car
conda install -c conda-forge pybullet
```

要求：

- 能成功创建 `car` 环境
- 能在该环境中运行 `python`
- 能成功导入 `pybullet`

### 任务 1：填写小车关节编号

在 `student_version/car.py` 中填入：

- 后轮驱动关节
- 前轮自由滚动关节
- 前轮转向关节

### 任务 2：补全转向控制函数

在 `student_version/car.py` 中补全：

- `_set_steering()`
- `set_motion()`

### 任务 3：补全组合按键逻辑

在 `student_version/controls.py` 中补全：

- `compute_motion_from_keys()`

### 任务 4：补全主循环里的控制调用

在 `student_version/main_keyboard_control.py` 中补全：

- `car.stop()`
- `car.set_motion(...)`

## 六、运行方式

先由学生自己创建并进入 `kpapp` 环境：

```bash
conda create -n kpapp python=3.10
conda activate kpapp
```

安装依赖：

```bash
conda install -c conda-forge pybullet
```

运行学生版：

```bash
python student_version/main_keyboard_control.py
```

运行答案版：

```bash
python solution_version/main_keyboard_control.py
```

## 七、验收标准

满足以下要求即可视为完成作业：

- 能成功创建并使用 `kpapp` conda 环境
- 程序能够正常启动
- 小车能够前进、后退、左转、右转、停止
- 能实现组合控制，例如“前进并右转”

## 八、提高要求

完成基础要求后，可以尝试以下扩展：

- 调整小车速度和转向参数，让操控更平稳
- 增加屏幕文字提示
- 增加障碍物
- 增加固定路线演示模式
- 增加“按 R 键回到起点”功能
