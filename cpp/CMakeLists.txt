cmake_minimum_required(VERSION 3.15)
project(MyCppProject VERSION 0.1.0 LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_EXPORT_COMPILE_COMMANDS ON)

add_executable(my_app src/main.cpp)
