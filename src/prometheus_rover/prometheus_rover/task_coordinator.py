import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from prometheus_rover.task_queue import TaskQueue, Task
from prometheus_rover.mock_navigation import MockNavigation
import json

class TaskCoordinator(Node):
    def __init__(self):
        super().__init__('task_coordinator') # task_coordinator isimli node olusturuyor
        self.queue = TaskQueue()
        self.current_task = None

        self.get_logger().info('🚀 Prometheus Task Coordinator Başlatıldı!')

        # Ana döngü: Her 1.0 saniyede bir (1 Tick) çalışır
        self.timer = self.create_timer(1.0, self.control_loop)

        # QR Dinleyicisi
        self.subscription = self.create_subscription(
            String, 'qr_code_data', self.qr_callback, 10
        )
        self.get_logger().info('📡 QR Kod Dinleyicisi Aktif: qr_code_data')

        # Durum Yayıncısı (Bridge için)
        self.status_pub = self.create_publisher(String, 'rover_status', 10)

    def publish_status(self, task):
        msg = String()
        data = task.to_dict()
        data["current_position"] = (
            MockNavigation.current_x,
            MockNavigation.current_y,
            MockNavigation.current_theta
        )
        msg.data = json.dumps(data)
        self.status_pub.publish(msg)

    def qr_callback(self, msg):
        try:
            task = Task.parse_qr(msg.data)
            self.queue.add_task(task)
            self.get_logger().info(f'📨 Yeni Görev Kuyruğa Eklendi: {task}')
        except ValueError as e:
            self.get_logger().error(f'QR Hata: {e}')

    def control_loop(self):
        if self.current_task is None:
            next_task = self.queue.get_next_task()

            if next_task:
                self.current_task = next_task
                self.get_logger().info(f'▶️ GÖREV BAŞLATILIYOR: {self.current_task}')
            else:
                return

        self.current_task.tick()
        status = self.current_task.status
        self.publish_status(self.current_task)

         # Mevcut konumu al

        curr_pos_str = f"({MockNavigation.current_x:.1f}, {MockNavigation.current_y:.1f})"

        if status == 'IN_PROGRESS':
            self.get_logger().info(
                f'⏳ İşleniyor: ID {self.current_task.task_id} | Konum: {curr_pos_str} | Tip: {self.current_task.task_type}'
            )

        elif status in ['SUCCESS', 'COMPLETED']:
            self.get_logger().info(f'✅ GÖREV TAMAMLANDI: ID {self.current_task.task_id} hedefe ulaştı.')
            self.current_task = None # Robotu boşa çıkar

        elif status == 'TIMEOUT':
            self.get_logger().warn(f'⏰ ZAMAN AŞIMI (TIMEOUT): ID {self.current_task.task_id} süresi doldu!')
            self.current_task = None

        elif status == 'FAILED':
            self.get_logger().error(f'❌ GÖREV BAŞARISIZ (FAILED): ID {self.current_task.task_id} bir hata ile karşılaştı.')
            self.current_task = None

def main(args=None):
    rclpy.init(args=args)
    node = TaskCoordinator()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()