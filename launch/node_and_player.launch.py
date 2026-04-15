import launch
from launch.actions import DeclareLaunchArgument as LaunchArg
from launch.actions import OpaqueFunction
from launch.substitutions import LaunchConfiguration as LaunchConfig
from launch_ros.actions import ComposableNodeContainer
from launch_ros.descriptions import ComposableNode


def launch_setup(context, *args, **kwargs):
    """Create composable node."""
    cam_name = LaunchConfig("camera_name")
    cam_str = cam_name.perform(context)
    container = ComposableNodeContainer(
        name="test_container",
        namespace="",
        package="rclcpp_components",
        executable="component_container",
        composable_node_descriptions=[
            ComposableNode(
                package="event_camera_node",
                plugin="EventCameraNode",
                name="event_camera_node",
                extra_arguments=[{
                    "use_intra_process_comms": True
                }],
            ),
            ComposableNode(
                package='rosbag2_transport',
                plugin='rosbag2_transport::Player',
                name='player',
                parameters=[
                    {
                        'play.topics': [['/event_camera/events']],
                        'play.start_paused': False,
                        'play.progress_bar_update_rate': 0,
                        'play.disable_keyboard_controls': True,
                        'play.rate': 10.0,
                        'storage.uri': LaunchConfig('bag'),
                        'storage.id': 'mcap'
                    }
                ],
                extra_arguments=[{'use_intra_process_comms': True}],
            )
        ],
        output="screen",
    )
    return [container]


def generate_launch_description():
    """Create composable node by calling opaque function."""
    return launch.LaunchDescription(
        [
            LaunchArg("camera_name", default_value=["event_camera"], description="camera name"),
            LaunchArg("bag", default_value=[""], description="name of input bag"),
            OpaqueFunction(function=launch_setup),
        ]
    )
