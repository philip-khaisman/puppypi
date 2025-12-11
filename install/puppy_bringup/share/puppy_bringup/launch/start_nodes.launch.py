from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='puppy_control',
            namespace='puppy_control',
            executable='puppy_control',
            name='puppy_control'
        ),
        Node(
            package='ros_robot_controller',
            namespace='ros_robot_controller',
            executable='ros_robot_controller',
            name='ros_robot_controller'
        ),
        Node(
            package='peripherals',
            namespace='joystick_control',
            executable='remote_control_joystick',
            name='joystick_control'
        ),
        Node(
            package='rosbridge_server',
            namespace='rosbridge_server',
            executable='rosbridge_websocket',
            name='rosbridge_server'
        ),
        Node(
            package='rosapi',
            namespace='rosapi',
            executable='rosapi_node',
            name='rosapi'
        ), 
        Node(
            package='usb_cam',
            namespace='usb_cam',
            executable='usb_cam_node_exe',
            name='usb_cam'
        ),
        Node(
            package='nmea_navsat_driver',
            namespace='nmea_navsat_driver',
            executable='nmea_serial_driver',
            name='nmea_navsat_driver',
            parameters=[{
                'baud': 9600
            }]
        )
    ])	
