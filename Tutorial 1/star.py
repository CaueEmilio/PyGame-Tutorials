import pygame
import random
from game_object import GameObject

class Star(GameObject):
    def __init__(self, width, height, star_width, star_height, star_vel):
        star_x = random.randint(0, width - star_width)
        super().__init__(
            star_x, -star_height,
            star_width, star_height,
            velocity=(0, star_vel * random.uniform(0.75, 2)),
            enable_gravity=False
        )
        self.color = random.choice(['azure4','brown3','cadetblue3','chocolate1','coral1','darkgoldenrod2'])

    def draw(self, screen):
        center = (self.rect.x + self.rect.width // 2, self.rect.y + self.rect.height // 2)
        pygame.draw.circle(screen, self.color, center, self.rect.width // 2)