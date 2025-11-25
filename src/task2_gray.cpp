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
    
    // TASK2：转换成灰度图
    Mat gray;
    cvtColor(img, gray, COLOR_BGR2GRAY);
    imwrite("task2_gray.jpg", gray);
    cout << "TASK2完成：灰度图已保存为 task2_gray.jpg" << endl;
    
    return 0;
}