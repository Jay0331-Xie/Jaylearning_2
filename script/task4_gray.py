import cv2
import numpy as np
import os

print("TASK4: 单RGB通道输出")

# 读取原始图片
img_path = "../images/test_image.jpg"
if not os.path.exists(img_path):
    print("错误：找不到图像文件", img_path)
    exit(1)

img = cv2.imread(img_path)
if img is None:
    print("错误：无法加载图像！")
    exit(1)

print("图像加载成功！尺寸:", img.shape[1], "x", img.shape[0])

# TASK4：单RGB输出
B, G, R = cv2.split(img)
zeros = np.zeros_like(B)

# 红色通道 (B=0, G=0, R=R)
red_channel = cv2.merge([zeros, zeros, R])
cv2.imwrite('task4_red.jpg', red_channel)

# 绿色通道 (B=0, G=G, R=0)
green_channel = cv2.merge([zeros, G, zeros])
cv2.imwrite('task4_green.jpg', green_channel)

# 蓝色通道 (B=B, G=0, R=0)
blue_channel = cv2.merge([B, zeros, zeros])
cv2.imwrite('task4_blue.jpg', blue_channel)

print("TASK4完成：单RGB通道图已保存")
print("生成文件: task4_red.jpg, task4_green.jpg, task4_blue.jpg")