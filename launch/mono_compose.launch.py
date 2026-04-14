import launch
from launch_ros.actions import LoadComposableNodes
from launch_ros.descriptions import ComposableNode


def generate_launch_description():
    return launch.LaunchDescription([
        LoadComposableNodes(
            target_container="metavision_driver_container",
            composable_node_descriptions=[
                ComposableNode(
                    package="event_camera_node",
                    plugin="EventCameraNode",
                    name="event_camera_node",
                    extra_arguments=[{
                        "use_intra_process_comms": True
                    }],
                ),
            ],
        ),
    ])
