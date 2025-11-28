import math

class MockNavigation:
    current_x = 0.0
    current_y = 0.0
    current_theta = 0.0

    def __init__(self):
        pass


    def move_to(self, target_pos, speed=1.0):
        target_x, target_y, target_theta = target_pos

        # Farkları hesapla
        dx = target_x - self.current_x
        dy = target_y - self.current_y
        distance = math.hypot(dx, dy)

        # Çok yaklaştıysak varmış sayalım `
        if distance < 0.1:
            self.current_x = target_x
            self.current_y = target_y
            self.current_theta = target_theta
            return True # Vardık

        # Vektör hesabı ile speed birim ilerle
        angle = math.atan2(dy, dx)
        self.current_x += math.cos(angle) * min(speed, distance) # min kısmı önemli yoksa ilerliyor ve geçiyor (overshoot)
        self.current_y += math.sin(angle) * min(speed, distance)
        self.current_theta = angle

        return False # Henüz varmadık

    def get_pose(self):
        return (self.current_x, self.current_y, self.current_theta)