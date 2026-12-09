import rclpy
from rclpy.node import Node
from trajectory_msgs.msg import JointTrajectory
import serial
import math

class HardwareBridge(Node):
    def __init__(self):
        super().__init__('hardware_bridge')
        self.subscription = self.create_subscription(
            JointTrajectory,
            '/arm_controller/joint_trajectory',
            self.listener_callback,
            10
        )
        try:
            self.ser = serial.Serial('/dev/ttyACM0', 115200, timeout=1)
        except Exception as e:
            self.get_logger().error(f'Failed to open serial port: {e}')
            self.ser = None

    def listener_callback(self, msg):
        if not msg.points or self.ser is None:
            return

        positions_rad = msg.points[0].positions

        angles_deg = []
        for rad in positions_rad:
            deg = int(math.degrees(rad) + 90)
            deg = max(0, min(180, deg))
            angles_deg.append(deg)

        data_str = f"{angles_deg[0]},{angles_deg[1]},{angles_deg[2]},{angles_deg[3]}\n"
        self.ser.write(data_str.encode('utf-8'))
        self.get_logger().info(f'Sent to Hardware: {data_str.strip()}')

def main(args=None):
    rclpy.init(args=args)
    node = HardwareBridge()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
