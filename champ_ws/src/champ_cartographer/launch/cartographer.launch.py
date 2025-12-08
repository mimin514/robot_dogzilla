from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    use_sim_time = LaunchConfiguration("use_sim_time")
    config_dir = PathJoinSubstitution(
        [FindPackageShare("champ_cartographer"), "config"]
    )

    return LaunchDescription(
        [
            DeclareLaunchArgument(
                "use_sim_time", default_value="true",
                description="Use simulation time"
            ),

            Node(
                package="cartographer_ros",
                executable="cartographer_node",
                name="cartographer_node",
                output="screen",
                parameters=[{"use_sim_time": use_sim_time}],
                arguments=[
                    "-configuration_directory", config_dir,
                    "-configuration_basename", "cartographer_2d.lua",
                ],
                remappings=[
                    ("scan", "scan"),  # nếu lidar topic là /scan
                ],
            ),

            Node(
                package="cartographer_ros",
                executable="cartographer_occupancy_grid_node",
                name="cartographer_occupancy_grid_node",
                output="screen",
                parameters=[
                    {"use_sim_time": use_sim_time},
                    {"resolution": 0.05},
                    {"publish_period_sec": 1.0},
                ],
            ),
        ]
    )
