from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        # Launch turtlesim
        Node(
            package='turtlesim',
            executable='turtlesim_node',
            name='turtlesim'
        ),

        # Launch go_to_goal node
        Node(
            package='bonus_task',
            executable='go_to_goal',
            name='go_to_goal',
            output='screen'
        ),

        # Launch goal_publisher node
        Node(
            package='bonus_task',
            executable='goal_publisher',
            name='goal_publisher',
            output='screen'
        ),
    ])
