from setuptools import find_packages, setup
import os
from glob import glob

package_name = 'assignment_arm_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.launch.py')),
        (os.path.join('share', package_name, 'urdf'), glob('urdf/*')),
        (os.path.join('share', package_name, 'config'), glob('config/*')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='mo3az',
    maintainer_email='mo3az@todo.todo',
    description='ROS 2 Assignment Arm Package',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'trajectory_publisher = assignment_arm_pkg.trajectory_publisher:main',
            'hardware_bridge = assignment_arm_pkg.hardware_bridge:main',
        ],
    },
)
