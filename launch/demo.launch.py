from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, LogInfo, GroupAction
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

def generate_launch_description():

    # Arguments
    topic_arg = DeclareLaunchArgument(
        'topic_name', default_value='chatter',
        description='Nom du topic')

    message_arg = DeclareLaunchArgument(
        'message', default_value='Hello ROS2 Jazzy!',
        description='Message a publier')

    rate_arg = DeclareLaunchArgument(
        'rate', default_value='2.0',
        description='Frequence de publication')

    topic = LaunchConfiguration('topic_name')
    message = LaunchConfiguration('message')
    rate = LaunchConfiguration('rate')

    # Publisher node
    publisher = Node(
        package='launch_demo',
        executable='publisher',
        name='my_publisher',
        parameters=[{
            'topic_name': topic,
            'message': message,
            'rate': rate,
        }],
        output='screen'
    )

    # Subscriber node
    subscriber = Node(
        package='launch_demo',
        executable='subscriber',
        name='my_subscriber',
        parameters=[{
            'topic_name': topic,
        }],
        output='screen'
    )

    return LaunchDescription([
        topic_arg,
        message_arg,
        rate_arg,
        LogInfo(msg='=== Lancement Launch Demo ==='),
        publisher,
        subscriber,
    ])
