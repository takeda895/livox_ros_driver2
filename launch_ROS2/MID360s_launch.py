# Copyright (c) 2022 Livox. All rights reserved.
# SPDX-License-Identifier: MIT

from pathlib import Path

from launch import LaunchDescription
from launch.actions import GroupAction, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource


def generate_launch_description():
    return LaunchDescription([
        GroupAction([
            IncludeLaunchDescription(
                PythonLaunchDescriptionSource(str(Path(__file__).with_name('MID360_launch.py'))),
                launch_arguments={'_mid360_config_file': 'MID360s_config.json'}.items(),
            ),
        ]),
    ])
