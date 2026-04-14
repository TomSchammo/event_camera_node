from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.conditions import IfCondition
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    # Declare arguments
    stereo_arg = DeclareLaunchArgument(
        'stereo',
        default_value='true',
        description=
        'Launch both left and right bridges (set false for single camera)')

    left_input_arg = DeclareLaunchArgument(
        'left_input',
        default_value='/event_cam_0/events',
        description='Input topic for left (master) camera')

    right_input_arg = DeclareLaunchArgument(
        'right_input',
        default_value='/event_cam_1/events',
        description='Input topic for right (slave) camera')

    # Left camera bridge (master)
    left_bridge = Node(
        package='event_camera_node',
        executable='event_camera_node',
        parameters=[{
            'is_master': True
        }],
        name='camera_left',
        remappings=[
            ('~/events_in', LaunchConfiguration('left_input')),
        ],
        output='screen',
    )

    # Right camera bridge (slave) - only if stereo
    right_bridge = Node(
        package='event_camera_node',
        executable='event_camera_node',
        parameters=[{
            'is_master': False
        }],
        name='camera_right',
        remappings=[
            ('~/events_in', LaunchConfiguration('right_input')),
        ],
        output='screen',
        condition=IfCondition(LaunchConfiguration('stereo')),
    )

    return LaunchDescription([
        stereo_arg,
        left_input_arg,
        right_input_arg,
        left_bridge,
        right_bridge,
    ])
