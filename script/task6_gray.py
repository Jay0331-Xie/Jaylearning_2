import cv2
import os

print("TASK6: 图像旋转45度")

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

# TASK6：旋转45度
(h, w) = img.shape[:2]
center = (w // 2, h // 2)
rotation_matrix = cv2.getRotationMatrix2D(center, 45, 1.0)
rotated = cv2.warpAffine(img, rotation_matrix, (w, h))
cv2.imwrite('task6_rotated_45.jpg', rotated)

print("TASK6完成：旋转45度已保存为 task6_rotated_45.jpg")