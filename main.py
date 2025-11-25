import os
import subprocess
import sys

def run_python_tasks():
    """运行所有Python任务"""
    print("=== 运行所有Python OpenCV任务 ===\n")
    
    # 切换到script目录运行Python任务
    os.chdir("script")
    
    tasks = [
        ("任务2: 灰度图转换", "task2_gray.py"),
        ("任务3: 背景变黑", "task3_blackbg.py"), 
        ("任务4: 单RGB输出", "task4_rgb.py"),
        ("任务5: 文字描边", "task5_contour.py"),
        ("任务6: 旋转45度", "task6_rotate.py")
    ]
    
    for task_name, script_name in tasks:
        print(f"{task_name}")
        try:
            result = subprocess.run([sys.executable, script_name], check=True, capture_output=True, text=True)
            print(result.stdout)
        except subprocess.CalledProcessError as e:
            print(f"错误: {e.stderr}")
        print()
    
    # 返回根目录
    os.chdir("..")

def run_cpp_tasks():
    """运行所有C++任务"""
    print("=== 运行所有C++ OpenCV任务 ===\n")
    
    # 切换到build目录运行C++任务
    os.chdir("build")
    
    tasks = [
        ("任务2: 灰度图转换", "./task2_gray"),
        ("任务3: 背景变黑", "./task3_blackbg"),
        ("任务4: 单RGB输出", "./task4_rgb"),
        ("任务5: 文字描边", "./task5_contour"),
        ("任务6: 旋转45度", "./task6_rotate")
    ]
    
    for task_name, executable in tasks:
        print(f"{task_name}")
        try:
            result = subprocess.run([executable], check=True, capture_output=True, text=True)
            print(result.stdout)
        except subprocess.CalledProcessError as e:
            print(f"错误: {e.stderr}")
        print()
    
    # 返回根目录
    os.chdir("..")

if __name__ == "__main__":
    # 运行Python任务
    run_python_tasks()
    
    # 运行C++任务  
    run_cpp_tasks()
    
    print("所有任务执行完成！")
    print("生成的图片文件:")
    print("Python版本在 script/ 目录")
    print("C++版本在 build/ 目录")