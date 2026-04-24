import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class Publisher(Node):
    def __init__(self):
        super().__init__('publisher')
        self.declare_parameter('topic_name', 'chatter')
        self.declare_parameter('message', 'Hello ROS2!')
        self.declare_parameter('rate', 1.0)

        topic = self.get_parameter('topic_name').value
        self._msg = self.get_parameter('message').value
        rate = self.get_parameter('rate').value

        self._pub = self.create_publisher(String, topic, 10)
        self._timer = self.create_timer(1.0/rate, self.callback)
        self.get_logger().info(f'Publisher pret sur {topic} !')

    def callback(self):
        msg = String()
        msg.data = self._msg
        self._pub.publish(msg)
        self.get_logger().info(f'Publie: {msg.data}')

def main():
    rclpy.init()
    rclpy.spin(Publisher())
    rclpy.shutdown()

if __name__ == '__main__':
    main()
