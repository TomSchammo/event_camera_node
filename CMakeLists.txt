cmake_minimum_required(VERSION 3.8)
project(event_camera_node)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED True)

set(CMAKE_BUILD_TYPE Release)

# find dependencies
find_package(ament_cmake REQUIRED)
find_package(rclcpp REQUIRED)
find_package(rclcpp_components REQUIRED)
find_package(event_camera_msgs REQUIRED)
find_package(event_camera_codecs REQUIRED)

if(BUILD_TESTING)
  find_package(ament_lint_auto REQUIRED)
  # the following line skips the linter which checks for copyrights
  # comment the line when a copyright and license is added to all source files
  set(ament_cmake_copyright_FOUND TRUE)
  # the following line skips cpplint (only works in a git repo)
  # comment the line when this package is in a git repo and when
  # a copyright and license is added to all source files
  set(ament_cmake_cpplint_FOUND TRUE)
  ament_lint_auto_find_test_dependencies()
endif()

add_library(event_camera_node_component SHARED src/main.cpp)
target_link_libraries(event_camera_node_component rclcpp::rclcpp ${event_camera_msgs_TARGETS} ${event_camera_codecs_TARGETS})
ament_target_dependencies(event_camera_node_component rclcpp_components)
rclcpp_components_register_nodes(event_camera_node_component "EventCameraNode")

add_executable(event_camera_node src/main.cpp)
target_link_libraries(event_camera_node rclcpp::rclcpp ${event_camera_msgs_TARGETS} ${event_camera_codecs_TARGETS})
ament_target_dependencies(event_camera_node rclcpp_components)

install(TARGETS event_camera_node_component
  ARCHIVE DESTINATION lib
  LIBRARY DESTINATION lib
  RUNTIME DESTINATION bin
)
install(TARGETS event_camera_node
  DESTINATION lib/${PROJECT_NAME}
)

install(DIRECTORY launch
  DESTINATION share/${PROJECT_NAME}
)

ament_package()
