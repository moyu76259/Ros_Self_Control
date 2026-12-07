#Launch组件
from launch import LaunchDescription

from launch_ros.actions import Node


def generate_launch_description():

    #加载并激活关节状态广播器
    joint_state_broadcaster_spawner = Node(
        package="controller_manager",
        executable="spawner",
        arguments=[
            "joint_state_broadcaster",
            "--controller-manager",
            "/controller_manager"
        ]
    )

    #加载并激活速度控制器
    simple_controller = Node(
        package="controller_manager",
        executable="spawner",
        arguments=[
            "simple_velocity_controller",
            "--controller-manager",
            "/controller_manager"
        ]
    )

    #统一启动
    return LaunchDescription([
        joint_state_broadcaster_spawner,
        simple_controller
    ])