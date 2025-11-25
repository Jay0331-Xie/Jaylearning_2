# OpenCV图像处理项目

这是一个基于OpenCV的图像处理练习项目，包含多种图像处理功能的实现。

## 项目结构

OPENCV_EXAM/
├── src/ # C++源代码文件
├── script/ # Python脚本文件
├── images/ # 示例图片
├── include/ # 头文件
├── CMakeLists.txt # C++项目配置
└── main.py # Python主程序（这个其实是多余的，不用管这个）
text


## 功能列表

### C++版本
- task2_gray.cpp - 图像灰度化处理
- task3_blackbg.cpp - 黑色背景处理
- task4_rgb.cpp - RGB通道处理
- task5_contour.cpp - 轮廓检测
- task6_rotate.cpp - 图像旋转

### Python版本
- task2_gray.py - 图像灰度化(Python实现)
- 其他Python脚本文件

## 运行方法

### C++程序

mkdir build && cd build
cmake .. && make
./task2_gray
text


### Python程序

cd script
python task2_gray.py
text


## 环境要求
- OpenCV 4.x
- C++编译器 (GCC/Clang)
- Python 3.8+
