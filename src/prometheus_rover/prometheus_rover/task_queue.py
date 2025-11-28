import math

from prometheus_rover.mock_navigation import MockNavigation

from prometheus_rover.websocket_bridge import WebSocketBridge


class Task:
    mock_navigation = MockNavigation()

    def __init__(self, task_id, x, y, theta, priority, task_type, timeout):
        self.task_id = task_id
        self.target_pos = (x, y, theta)
        self.priority = priority
        self.task_type = task_type

        self.timeout = timeout

        self.status = 'PENDING'

        self.elapsed_ticks = 0

    def __repr__(self):
        return f"[{self.task_type.upper()} {self.task_id} | Öncelik:{self.priority} | Durum:{self.status} ]"

    def to_dict(self):
        return {
                "task_id": self.task_id,
                "status": self.status,
                "type": self.task_type,
                "priority": self.priority,
                "target": self.target_pos
        }

    def check_timeout(self):
        if self.elapsed_ticks > self.timeout:
            self.status = 'TIMEOUT'
            return True
        return False

    def tick(self):
        raise NotImplementedError("Base Task sınıfının tick metodu çağrılamaz!")

    @staticmethod
    def parse_qr(qr_string):
        # Fazlasıyla strip methodu kullanıyorum, gerek yok ama boşluklu gelirse problem yaratmasın diye yapıyorum
        try:
            data = {}
            pairs = qr_string.strip().split(';')
            for pair in pairs:
                if not pair.strip(): continue
                key, value = pair.strip().split(':')
                data[key.strip()] = value.strip()

            tid = int(data['ID'])
            pos = data['POS'].split(',')
            x, y, theta = float(pos[0]), float(pos[1]), float(pos[2])
            prio = int(data['PRIO'])
            ttype = data['TYPE'].lower()
            tout = float(data['TIMEOUT'])

            if ttype == 'pickup': return PickupTask(tid, x, y, theta, prio, ttype, tout)
            elif ttype == 'delivery': return DeliveryTask(tid, x, y, theta, prio, ttype, tout)
            elif ttype == 'scan': return ScanTask(tid, x, y, theta, prio, ttype, tout)
            elif ttype == 'wait': return WaitTask(tid, x, y, theta, prio, ttype, tout)
            else: raise ValueError(f"Bilinmeyen Tip: {ttype}")

        except Exception as e:
            raise ValueError(f"QR Parse Hatası: {e}") # kendi attığım hatayı atıp tutuyorum ama hata handle mekanizmasuı olursa buraya kurulacak

# --- ALT SINIFLAR (SUBCLASSES) ---

class PickupTask(Task):
    def tick(self):
        if self.status == 'PENDING':
            self.status = 'IN_PROGRESS'

        self.elapsed_ticks += 1

        if self.check_timeout(): return

        if Task.mock_navigation.move_to(self.target_pos):
            self.status = 'SUCCESS'
        WebSocketBridge

class DeliveryTask(Task):
    def tick(self):
        if self.status == 'PENDING':
            self.status = 'IN_PROGRESS'

        self.elapsed_ticks += 1

        if self.check_timeout(): return

        if Task.mock_navigation.move_to(self.target_pos):
            self.status = 'SUCCESS'

class ScanTask(Task):
    def tick(self):
        if self.status == 'PENDING':
            self.status = 'IN_PROGRESS'

        self.elapsed_ticks += 1

        if self.check_timeout(): return

        if Task.mock_navigation.move_to(self.target_pos):
            self.status = 'SUCCESS'

class WaitTask(Task):
    # TIMEOUT-1 saniye bekleyeceğini varsayıyorum
    def tick(self):
        if self.status == 'PENDING':
            self.status = 'IN_PROGRESS'

        self.elapsed_ticks += 1

        if self.elapsed_ticks == self.timeout-1:
            self.status = 'COMPLETED'

class TaskQueue:
    def __init__(self):
        self.queue = []

    def add_task(self, task):
        self.queue.append(task)
        self.queue.sort(key=lambda t: t.priority)
        # daha optimize yolları vardır ama zaten task sınıfının uzunluğu kısa olacağı için overengineerlığa gerek yok

    def get_next_task(self):
        for task in self.queue:
            if task.status == 'PENDING':
                return task
        return None