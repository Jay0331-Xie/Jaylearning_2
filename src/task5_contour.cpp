#include <opencv2/opencv.hpp>
#include <iostream>

using namespace cv;
using namespace std;

int main() {
    // 读取原始图片
    Mat img = imread("../images/test_image.jpg");
    if (img.empty()) {
        cout << "错误：无法加载图像！" << endl;
        return -1;
    }
    
    cout << "图像加载成功！尺寸: " << img.cols << "x" << img.rows << endl;
    
    // TASK5：用红线描边文字
    // 先转灰度图
    Mat gray;
    cvtColor(img, gray, COLOR_BGR2GRAY);
    
    // 二值化
    Mat binary;
    threshold(gray, binary, 127, 255, THRESH_BINARY_INV);
    
    // 膨胀
    Mat kernel = getStructuringElement(MORPH_RECT, Size(3, 3));
    Mat dilated;
    dilate(binary, dilated, kernel);
    
    // 查找轮廓
    vector<vector<Point>> contours;
    findContours(dilated, contours, RETR_EXTERNAL, CHAIN_APPROX_SIMPLE);
    
    // 绘制轮廓
    Mat img_task5 = img.clone();
    drawContours(img_task5, contours, -1, Scalar(0, 0, 255), 2);
    imwrite("task5_red_contour.jpg", img_task5);
    
    cout << "TASK5完成：文字描边已保存为 task5_red_contour.jpg" << endl;
    cout << "找到轮廓数量: " << contours.size() << endl;
    
    return 0;
}