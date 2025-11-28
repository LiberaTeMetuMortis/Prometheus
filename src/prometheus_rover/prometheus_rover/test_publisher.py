import rclpy
from rclpy.node import Node
from std_msgs.msg import String
import time

class TestScenarioRunner(Node):
    def __init__(self):
        super().__init__('test_scenario_runner')
        
        # Publish atacağız
        self.publisher_ = self.create_publisher(String, 'qr_code_data', 10)
        
        self.get_logger().info('🧪 Test Senaryosu Başlatılıyor... (3 sn bekleme)')
        
        # 3sn bekleyip atmaya başlıyoruz taskleri
        self.timer = self.create_timer(3.0, self.run_scenario)
        self.step = 0

    def run_scenario(self):
        # SENARYO: 3 farklı görev yollayacağız.
        # Beklenti: Priority 1 olan en son yollansa bile, Coordinator onu öne almalı.
        # Ek olarak elindeki task bitmeden sıradaki taske geçmiyor, aslında TASK_CANCEL sinyali falan implement edebilirdik çok acil taskler için ama yoktu pdfte

        test_cases = [
            # 1. Normal bir görev (Priority 3)
            "ID:501;POS:10.0,10.0,0.0;PRIO:3;TYPE:scan;TIMEOUT:60",
            
            # 2. Çok acil olmayan görev (Priority 5)
            "ID:502;POS:20.0,20.0,0.0;PRIO:5;TYPE:wait;TIMEOUT:120",
            
            # 3. ÇOK ACİL GÖREV (Priority 1)
            "ID:503;POS:5.0,5.0,1.57;PRIO:1;TYPE:pickup;TIMEOUT:30"
        ]

        if self.step < len(test_cases): # Tüm testleri attığından emin oluyoz
            msg = String()
            msg.data = test_cases[self.step]
            
            self.publisher_.publish(msg)
            self.get_logger().info(f'📤 [Adım {self.step+1}] Gönderildi: ID {msg.data.split(";")[0]}')
            
            self.step += 1
        else:
            self.get_logger().info('✅ Tüm test verileri gönderildi. Node kapanıyor.')
            self.timer.cancel()
            raise SystemExit    # Programdan çık

def main(args=None):
    rclpy.init(args=args)
    node = TestScenarioRunner()
    try:
        rclpy.spin(node)
    except SystemExit:
        pass
    node.destroy_node()
    rclpy.shutdown()