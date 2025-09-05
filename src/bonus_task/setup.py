from setuptools import setup

package_name = 'bonus_task'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        # Install launch directory
        ('share/' + package_name + '/launch', ['bonus_task/launch/square.launch.py']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='your_name',
    maintainer_email='your@email.com',
    description='Bonus task for turtlesim square path',
    license='Apache License 2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'goal_publisher = bonus_task.goal_publisher:main',
            'go_to_goal = bonus_task.go_to_goal:main',
        ],
    },
)
