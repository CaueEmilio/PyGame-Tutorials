import pygame
import random
from star import Star

class StarManager:
    def __init__(self, width, height, star_width, star_height, star_vel):
        self.WIDTH = width
        self.HEIGHT = height
        self.star_width = star_width
        self.star_height = star_height
        self.star_vel = star_vel
        self.stars = []
        self.star_add_increment = 2000
        self.last_star_time = pygame.time.get_ticks()

    def reset(self):
        self.stars.clear()
        self.star_add_increment = 2000
        self.last_star_time = pygame.time.get_ticks()

    def count_stars(self):
        current_time_ms = pygame.time.get_ticks()
        if current_time_ms - self.last_star_time >= self.star_add_increment:
            for _ in range(random.randint(4, 7)):
                self.stars.append(Star(self.WIDTH, self.HEIGHT, self.star_width, self.star_height, self.star_vel))
            self.star_add_increment = max(200, self.star_add_increment - 50)
            self.last_star_time = current_time_ms

    def update_and_draw(self, screen, player_rect, lost_surf, lost_rect):
        for star in self.stars[:]:
            star.update()
            if star.rect.y > self.HEIGHT:
                self.stars.remove(star)
            else:
                star.draw(screen)
                if star.rect.colliderect(player_rect):
                    self.stars.remove(star)
                    screen.blit(lost_surf, lost_rect)
                    return False
        return True