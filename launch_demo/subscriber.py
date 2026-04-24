import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class Subscriber(Node):
    def __init__(self):
        super().__init__('subscriber')
        self.declare_parameter('topic_name', 'chatter')
        topic = self.get_parameter('topic_name').value
        self.create_subscription(String, topic, self.callback, 10)
        self.get_logger().info(f'Subscriber pret sur {topic} !')

    def callback(self, msg):
        self.get_logger().info(f'Recu: {msg.data}')

def main():
    rclpy.init()
    rclpy.spin(Subscriber())
    rclpy.shutdown()

if __name__ == '__main__':
    main()
