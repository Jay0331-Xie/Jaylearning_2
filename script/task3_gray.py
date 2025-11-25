import cv2
import numpy as np
import os

print("TASK3: 背景白色变黑色")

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

# TASK3：背景白色变黑色
lower_white = np.array([200, 200, 200])
upper_white = np.array([255, 255, 255])
white_mask = cv2.inRange(img, lower_white, upper_white)
img_task3 = img.copy()
img_task3[white_mask > 0] = [0, 0, 0]
cv2.imwrite('task3_black_bg.jpg', img_task3)
print("TASK3完成：背景变黑已保存为 task3_black_bg.jpg")