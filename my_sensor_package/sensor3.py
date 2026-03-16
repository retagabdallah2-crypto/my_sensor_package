import rclpy
from std_msgs.msg import String

def main(args=None):
    rclpy.init(args=args)
    node = rclpy.create_node('sensor3')
    publisher = node.create_publisher(String, 'robot_sensors', 10)
    msg = String()
######################################
    def timer_callback():
        msg.data = 'velocity: 10 m'
        publisher.publish(msg)
        node.get_logger().info('publishing sensor velocity: "%s"' % msg.data)
#############################################
    timer = node.create_timer(0.5, timer_callback)
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown() 

if __name__ == '__main__' :
    main()       