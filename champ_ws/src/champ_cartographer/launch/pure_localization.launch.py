from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    use_sim_time = LaunchConfiguration("use_sim_time")
    pbstream_file = LaunchConfiguration("pbstream_file")

    config_dir = PathJoinSubstitution(
        [FindPackageShare("champ_cartographer"), "config"]
    )

    return LaunchDescription(
        [
            DeclareLaunchArgument(
                "use_sim_time",
                default_value="true",
                description="Use simulation time",
            ),

            DeclareLaunchArgument(
                "pbstream_file",
                default_value="/home/yahboom/maps/my_map.pbstream",
                description="Path to saved Cartographer state (.pbstream)",
            ),

            Node(
                package="cartographer_ros",
                executable="cartographer_node",
                name="cartographer_localization",
                output="screen",
                parameters=[
                    {"use_sim_time": use_sim_time},
                   # {"load_state_filename": pbstream_file},
                   # {"start_trajectory_with_default_topics": True},
                ],
                arguments=[
                    "-configuration_directory", config_dir,
                    "-configuration_basename", "cartographer_2d.lua",
                    "-load_state_filename", pbstream_file,
                ],
                remappings=[
                    ("scan", "scan"),
                ],
            ),

            Node(
                package="cartographer_ros",
                executable="cartographer_occupancy_grid_node",
                name="occupancy_grid_localization",
                output="screen",
                parameters=[
                    {"use_sim_time": use_sim_time},
                    {"resolution": 0.05},
                    {"publish_period_sec": 1.0},
                ],
            ),
        ]
    )

