import os
import pygame

class GameUtils:
    def __init__(self, width, height):
        self.WIDTH = width
        self.HEIGHT = height

    def resource_path(self, relative_path):
        base_path = os.path.dirname(__file__)
        return os.path.join(base_path, relative_path)

    def load_image(self, filepath):
        try:
            image = pygame.image.load(filepath).convert_alpha()
        except pygame.error:
            image = pygame.Surface((self.WIDTH, self.HEIGHT))
            image.fill('darkorchid4')
        return image

    def display_score(self, screen, font, game_active, start_time, last_score, color='darkorchid3'):
        if game_active:
            score = int(pygame.time.get_ticks()/1000) - start_time
        else:
            score = last_score
        score_surf = font.render(f'SCORE: {score}', False, color)
        score_rect = score_surf.get_rect(center=(self.WIDTH/2, 50))
        screen.blit(score_surf, score_rect)

