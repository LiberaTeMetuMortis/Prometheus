import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from websocket import create_connection
import threading
import time

class WebSocketBridge(Node):
    def __init__(self):
        super().__init__('websocket_bridge')

        self.ws_url = "ws://localhost:8000/ws"
        self.ws = None
        self.is_connected = False

        self.subscription = self.create_subscription(
            String,
            'rover_status',
            self.listener_callback,
            10
        )

        # ROS döngüsünü bloklamamak için bağlantı işini ayrı bir threadde yapıyoruz
        self.connect_thread = threading.Thread(target=self.connection_loop, daemon=True)
        self.connect_thread.start()

        self.get_logger().info(f'🌐 Bridge Başlatıldı. Hedef: {self.ws_url}')

    def connection_loop(self):
        while rclpy.ok():
            try:
                if not self.is_connected:
                    self.get_logger().info(f'Bağlanıyor: {self.ws_url}...')
                    self.ws = create_connection(self.ws_url)
                    self.is_connected = True
                    self.get_logger().info('✅ Sunucuya Bağlandı!')

                # Bağlantıyı canlı tutmak için bekle
                time.sleep(1)

            except Exception as e:
                self.is_connected = False
                self.get_logger().warn(f'⚠️ Bağlantı Hatası: {e}')
                time.sleep(3)

    def listener_callback(self, msg):
        if self.is_connected and self.ws:
            try:
                self.ws.send(msg.data)
            except Exception as e:
                self.get_logger().error(f'❌ Gönderim Hatası: {e}')
                self.is_connected = False
                self.ws.close()


def main(args=None):
    rclpy.init(args=args)
    node = WebSocketBridge()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()