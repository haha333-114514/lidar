from setuptools import find_packages
from setuptools import setup

setup(
    name='direct_visual_lidar_calibration',
    version='0.0.0',
    packages=find_packages(
        include=('direct_visual_lidar_calibration', 'direct_visual_lidar_calibration.*')),
)
