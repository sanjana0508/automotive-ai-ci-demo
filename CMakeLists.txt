cmake_minimum_required(VERSION 3.16)

project(AutomotiveAebDemo LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

include(FetchContent)
FetchContent_Declare(
    googletest
    GIT_REPOSITORY https://github.com/google/googletest.git
    GIT_TAG v1.15.2
    GIT_SHALLOW TRUE
)

set(gtest_force_shared_crt ON CACHE BOOL "" FORCE)

FetchContent_MakeAvailable(googletest)

enable_testing()
add_library(aeb_controller
    src/aeb_controller.cpp
)

target_include_directories(aeb_controller PUBLIC
    ${CMAKE_CURRENT_SOURCE_DIR}/include
)

add_executable(aeb_tests
    tests/test_aeb_controller.cpp
)

target_link_libraries(aeb_tests PRIVATE
    aeb_controller
    GTest::gtest_main
)

include(GoogleTest)
gtest_discover_tests(aeb_tests)
