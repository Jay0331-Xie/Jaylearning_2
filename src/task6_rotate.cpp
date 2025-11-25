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
    
    // TASK6：旋转45度
    Point2f center(img.cols / 2.0, img.rows / 2.0);
    Mat rotation_matrix = getRotationMatrix2D(center, 45, 1.0);
    Mat rotated;
    warpAffine(img, rotated, rotation_matrix, img.size());
    imwrite("task6_rotated_45.jpg", rotated);
    
    cout << "TASK6完成：旋转45度已保存为 task6_rotated_45.jpg" << endl;
    
    return 0;
}