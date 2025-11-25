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
    
    // TASK3：背景白色变黑色
    Mat img_task3 = img.clone();
    Scalar lower_white = Scalar(200, 200, 200);
    Scalar upper_white = Scalar(255, 255, 255);
    Mat white_mask;
    inRange(img_task3, lower_white, upper_white, white_mask);
    img_task3.setTo(Scalar(0, 0, 0), white_mask);
    imwrite("task3_black_bg.jpg", img_task3);
    cout << "TASK3完成：背景变黑已保存为 task3_black_bg.jpg" << endl;
    
    return 0;
}