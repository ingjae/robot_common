"""Logging utilities."""

import rclpy
from rclpy.logging import get_logger as rclpy_get_logger


def get_logger(name: str):
    """Get a ROS2 logger with the given name."""
    return rclpy_get_logger(name)
