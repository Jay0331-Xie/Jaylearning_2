import cv2
import os

print("TASK2: 灰度图转换")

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

# TASK2：转换成灰度图
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
cv2.imwrite('task2_gray.jpg', gray)
print("TASK2完成：灰度图已保存为 task2_gray.jpg")