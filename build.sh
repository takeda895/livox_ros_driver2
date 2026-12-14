#!/bin/bash

readonly VERSION_ROS1="ROS1"
readonly VERSION_ROS2="ROS2"
readonly VERSION_HUMBLE="humble"
readonly VERSION_JAZZY="jazzy"

cd "$(dirname "$0")" || exit 1
echo "Working Path: $(pwd)"

ROS_VERSION=""
ROS_DISTRO=""

# Set working ROS version
if [ "$1" = "ROS2" ]; then
    ROS_VERSION=${VERSION_ROS2}
elif [ "$1" = "humble" ]; then
    ROS_VERSION=${VERSION_ROS2}
    ROS_DISTRO=${VERSION_HUMBLE}
elif [ "$1" = "jazzy" ]; then
    ROS_VERSION=${VERSION_ROS2}
    ROS_DISTRO=${VERSION_JAZZY}
elif [ "$1" = "ROS1" ]; then
    ROS_VERSION=${VERSION_ROS1}
else
    echo "Invalid Argument"
    exit 1
fi
echo "ROS version is: $ROS_VERSION"

if [ "$ROS_VERSION" = "$VERSION_ROS1" ]; then
    # Clean the workspace before the ROS 1 catkin build.
    rm -rf ../../build/ ../../devel/ ../../install/
    if [ -f ../CMakeLists.txt ]; then
        rm -f ../CMakeLists.txt
    fi
    cp --remove-destination package_ROS1.xml package.xml || exit 1
    cd ../../ || exit 1
    catkin_make -DROS_EDITION="${VERSION_ROS1}"
else
    cp --remove-destination package_ROS2.xml package.xml || exit 1
    cd ../../ || exit 1
    colcon build --packages-select livox_ros_driver2 \
        --cmake-args -DROS_EDITION="${VERSION_ROS2}" -DDISTRO_ROS="${ROS_DISTRO}"
fi
