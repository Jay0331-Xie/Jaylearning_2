cmake_minimum_required(VERSION 3.10)
project(OpenCV_Exam)

set(CMAKE_CXX_STANDARD 11)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

find_package(OpenCV REQUIRED)
include_directories(${OpenCV_INCLUDE_DIRS})

add_executable(task2_gray src/task2_gray.cpp)
add_executable(task3_blackbg src/task3_blackbg.cpp)
add_executable(task4_rgb src/task4_rgb.cpp)
add_executable(task5_contour src/task5_contour.cpp)
add_executable(task6_rotate src/task6_rotate.cpp)

target_link_libraries(task2_gray ${OpenCV_LIBS})
target_link_libraries(task3_blackbg ${OpenCV_LIBS})
target_link_libraries(task4_rgb ${OpenCV_LIBS})
target_link_libraries(task5_contour ${OpenCV_LIBS})
target_link_libraries(task6_rotate ${OpenCV_LIBS})