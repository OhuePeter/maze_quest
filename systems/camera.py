# systems/camera.py

from settings import WIDTH, HEIGHT

class Camera:

    def __init__(self):

        self.x = 0
        self.y = 0

        self.smoothing = 0.08

    def update(self, target):

        target_x = (
            target.rect.centerx -
            WIDTH // 3
        )

        target_y = (
            target.rect.centery -
            HEIGHT // 2
        )

        self.x += (
            target_x - self.x
        ) * self.smoothing

        self.y += (
            target_y - self.y
        ) * self.smoothing

    def apply_rect(self, rect):

        return rect.move(
            -int(self.x),
            -int(self.y)
        )
