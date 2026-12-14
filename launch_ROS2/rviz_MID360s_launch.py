# Copyright (c) 2022 Livox. All rights reserved.
# SPDX-License-Identifier: MIT

from pathlib import Path

from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource


def generate_launch_description():
    return LaunchDescription([
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(str(Path(__file__).with_name('MID360s_launch.py')))
        ),
    ])
