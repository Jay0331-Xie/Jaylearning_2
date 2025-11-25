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
    
    // TASK4：单RGB输出
    vector<Mat> channels;
    split(img, channels);
    
    Mat zeros = Mat::zeros(img.size(), CV_8UC1);
    
    vector<Mat> red_merge = {zeros, zeros, channels[2]};
    Mat red_channel;
    merge(red_merge, red_channel);
    imwrite("task4_red.jpg", red_channel);
    
    vector<Mat> green_merge = {zeros, channels[1], zeros};
    Mat green_channel;
    merge(green_merge, green_channel);
    imwrite("task4_green.jpg", green_channel);
    
    vector<Mat> blue_merge = {channels[0], zeros, zeros};
    Mat blue_channel;
    merge(blue_merge, blue_channel);
    imwrite("task4_blue.jpg", blue_channel);
    
    cout << "TASK4完成：单RGB通道图已保存" << endl;
    cout << "生成文件: task4_red.jpg, task4_green.jpg, task4_blue.jpg" << endl;
    
    return 0;
}