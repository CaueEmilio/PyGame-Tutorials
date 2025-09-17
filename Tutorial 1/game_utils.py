import os
import pygame

class GameUtils:
    def __init__(self, width, height, font_path):
        self.WIDTH = width
        self.HEIGHT = height
        self.font_path = font_path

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

    def display_score(self, screen, font, game_active, start_time, last_score):
        if game_active:
            score = int(pygame.time.get_ticks()/1000) - start_time
        else:
            score = last_score
        score_surf = font.render(f'SCORE: {score}', False, 'white')
        score_rect = score_surf.get_rect(center=(self.WIDTH/2, 50))
        screen.blit(score_surf, score_rect)

    def player_animation(self, player_rect, player_surf, player_jump, player_walk, player_stand, move, player_index):
        if player_rect.bottom < self.HEIGHT - 60 and move == 'jump':
            player_surf = player_jump
        elif move != 'stand':
            player_index += 0.1
            if player_index >= len(player_walk):
                player_index = 0
            if move == 'left':
                player_surf = pygame.transform.flip(player_walk[int(player_index)], True, False)
            elif move == 'right':
                player_surf = player_walk[int(player_index)]
            else:
                player_surf = player_stand
        else:
            player_surf = player_stand
        return player_surf, player_index