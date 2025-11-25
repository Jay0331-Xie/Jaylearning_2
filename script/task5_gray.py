import cv2
import numpy as np
import os

print("TASK5: 文字红线描边")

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

# TASK5：用红线描边文字
# 先转灰度图
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# 二值化 (反向，因为文字是深色的)
_, binary = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY_INV)

# 膨胀，连接文字笔画
kernel = np.ones((3, 3), np.uint8)
dilated = cv2.dilate(binary, kernel, iterations=1)

# 查找轮廓
contours, _ = cv2.findContours(dilated, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

# 在原图上用红线绘制轮廓
img_task5 = img.copy()
cv2.drawContours(img_task5, contours, -1, (0, 0, 255), 2)
cv2.imwrite('task5_red_contour.jpg', img_task5)

print("TASK5完成：文字描边已保存为 task5_red_contour.jpg")
print("找到轮廓数量:", len(contours))