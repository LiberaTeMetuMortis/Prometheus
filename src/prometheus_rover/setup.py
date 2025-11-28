from setuptools import find_packages, setup

package_name = 'prometheus_rover'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='root',
    maintainer_email='root@todo.todo',
    description='Prometheus Autonomous Logistics Rover Task Coordinator',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'coordinator = prometheus_rover.task_coordinator:main',
            'sub_test = prometheus_rover.test_publisher:main',
            'bridge = prometheus_rover.websocket_bridge:main',
        ],
    },
)