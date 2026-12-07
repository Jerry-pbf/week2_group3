# Week2 实验报告
## 一、实验环境
- 操作系统：Ubuntu 20.04
- ROS 版本：Noetic
- 开发工具：VSCode、g++、python3、git
My github address is https://github.com/Jerry-pbf/week2_group3
## 二、实验目的
1. 掌握 Linux 常用文件、搜索、软件安装、进程管理命令。
2. 熟悉 Python 基础输入输出与简单运算。
3. 验证 ROS 基础环境，理解 ROS 节点、话题通信机制。
4. 掌握 turtlesim 仿真，使用话题控制小乌龟运动。

## 三、实验内容与结果

### 任务1 Linux 基础命令
1. 文件创建、移动、删除：使用 `mkdir`、`touch`、`mv`、`rm` 完成文件操作。
![文件创建重命名删除](image/1-1.png)

2. grep 文本搜索：`grep -rn` 递归搜索目录内文本，`-n` 输出行号。
![grep搜索](image/1-2.png)

3. 软件安装与验证：`apt update`、`apt install tree`，使用 `dpkg -l` 校验安装结果。
![apt安装tree](image/1-3.png)

4. 进程管理：`ps aux` 查看进程，`kill` 终止后台进程。
![ps和kill进程](image/1-4.png)

### 任务2 Python 基础
1. `hello.py`：输出 Hello, Python!
![hello.py运行结果](image/2-1.png)

2. `sum.py`：接收两个整数输入，计算并输出两数之和。
![sum.py运行结果](image/2-2.png)

### 任务3 ROS 环境验证
执行 `roscore`、`rosnode list`，查看 ROS 环境变量，确认 ROS 正常可用。
![ROS环境验证](image/3-1.png)

### 任务4 ROS 节点通信
创建 catkin 工作空间，新建 `beginner_tutorials` 功能包，编写 `talker.py` 发布消息、`listener.py` 订阅消息。
- 运行 talker 与 listener，实现话题通信。
- 使用 `rqt_graph` 查看节点拓扑图。
- 思考题：如果去掉 listener 中的 `anonymous=True`，启动第二个 listener 会报错，因为 ROS 不允许同名节点同时运行。

![talker与listener运行](image/4-1.png)
![rqt_graph节点图](image/4-2.png)

### 任务5 turtlesim 小乌龟仿真
1. 键盘控制小乌龟：`turtlesim_node` + `turtle_teleop_key`。
![键盘控制小乌龟](image/5-1.png)

2. 使用 `rostopic pub` 向 `/turtle1/cmd_vel` 发送 `geometry_msgs/Twist` 消息，控制小乌龟直线移动。
![rostopic pub直线运动](image/5-2.png)

3. `draw_circle.py` 脚本持续发送速度指令，让小乌龟画出圆形轨迹。
![小乌龟画圆](image/5-3.png)

## 四、实验问题与解决
1. 运行 ROS 节点提示找不到包：需要执行 `source devel/setup.bash` 加载工作空间环境。
2. 节点重名报错：添加 `anonymous=True`，让节点自动分配唯一名称。
3. 图片在 Markdown 不显示：检查图片路径，文件名不要有空格、中文。

## 五、实验总结
本次实验完成 Linux 命令练习、Python 基础、ROS 节点通信、turtlesim 仿真。理解了 ROS 中节点、话题、消息的基本概念，掌握了使用命令行控制仿真小乌龟的方法。

## 六、附件
- `scripts/hello_ros.py`
- `scripts/talker.py`
- `scripts/listener.py`
- `scripts/draw_circle.py`
- `task2/hello.py`
- `task2/sum.py`