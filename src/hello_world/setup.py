from setuptools import find_packages, setup

package_name = 'hello_world'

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
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            "hello_world_talk = hello_world.hello_world_talker:main",
            "hello_world_listen = hello_world.hello_world_listener:main",
            "battery_listen = hello_world.battery_listener:main",
            "osh_puppy_bridge = hello_world.osh_puppy_bridge.main"
        ],
    },
)
