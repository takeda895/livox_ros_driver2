# Copyright (c) 2022 Livox. All rights reserved.
# SPDX-License-Identifier: MIT

from ipaddress import IPv4Address
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, OpaqueFunction, RegisterEventHandler
from launch.conditions import IfCondition
from launch.event_handlers import OnShutdown
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def launch_driver(context):
    config_dir = Path(__file__).parent.parent / 'config'
    config_filename = LaunchConfiguration(
        '_mid360_config_file', default='MID360_config.json'
    ).perform(context)
    config_path = config_dir / config_filename
    lidar_ip = LaunchConfiguration('lidar_ip').perform(context)

    actions = []
    if lidar_ip:
        try:
            lidar_ip = str(IPv4Address(lidar_ip))
        except ValueError as exc:
            raise ValueError(f'lidar_ip must be an IPv4 address, got {lidar_ip!r}') from exc

        config = json.loads(config_path.read_text(encoding='utf-8'))
        if not config.get('lidar_configs'):
            raise ValueError(f'{config_path} must have a lidar_configs entry to use lidar_ip')
        config['lidar_configs'][0]['ip'] = lidar_ip

        temp_dir = TemporaryDirectory(prefix='livox-mid360-')
        config_path = Path(temp_dir.name) / config_filename
        config_path.write_text(json.dumps(config, indent=2) + '\n', encoding='utf-8')
        actions.append(RegisterEventHandler(OnShutdown(
            on_shutdown=[OpaqueFunction(function=lambda _: temp_dir.cleanup())]
        )))

    actions.append(Node(
        package='livox_ros_driver2',
        executable='livox_ros_driver2_node',
        name='livox_lidar_publisher',
        output='screen',
        parameters=[{
            'xfer_format': 0,  # Publish PointCloud2.
            'multi_topic': 0,
            'data_src': 0,
            'publish_freq': 10.0,
            'output_data_type': 0,
            'frame_id': 'livox_frame',
            'lvx_file_path': '/home/livox/livox_test.lvx',
            'user_config_path': str(config_path),
            'cmdline_input_bd_code': 'livox0000000001',
        }],
    ))
    return actions


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument(
            'rviz', default_value='true', description='Start RViz (true or false).'
        ),
        DeclareLaunchArgument(
            'lidar_ip',
            default_value='',
            description='Override lidar_configs[0].ip with an IPv4 address.',
        ),
        OpaqueFunction(function=launch_driver),
        Node(
            package='rviz2',
            executable='rviz2',
            output='screen',
            arguments=[
                '--display-config',
                str(Path(__file__).parent.parent / 'config' / 'display_point_cloud_ROS2.rviz'),
            ],
            condition=IfCondition(LaunchConfiguration('rviz')),
        ),
    ])
