from setuptools import setup

package_name = 'robot_nav'

setup(
    name=package_name,
    version='0.0.1',
    packages=[package_name],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='your_name',
    maintainer_email='you@example.com',
    description='Basic ROS2 robot navigation demo',
    license='MIT',
    entry_points={
        'console_scripts': [
            'nav_publisher = robot_nav.nav_publisher:main',
            'nav_controller = robot_nav.nav_controller:main',
        ],
    },
)
