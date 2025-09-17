import pygame
from game_object import GameObject

class Player(GameObject):
    def __init__(self, utils, ground_rect):
        super().__init__(
            200, utils.HEIGHT - 60, 0, 0,
            velocity=(0, 0),
            enable_gravity=True,
            clamp_horizontal=True,
            screen_width=utils.WIDTH
        )
        self.utils = utils
        self.ground_rect = ground_rect

        # Load sprites
        self.player_walk = [
            utils.load_image(utils.resource_path('graphics/Player/player_walk_1.png')),
            utils.load_image(utils.resource_path('graphics/Player/player_walk_2.png'))
        ]
        self.player_stand = utils.load_image(utils.resource_path('graphics/Player/player_stand.png'))
        self.player_jump = utils.load_image(utils.resource_path('graphics/Player/jump.png'))

        # Initial state
        self.index = 0
        self.surf = self.player_stand
        self.rect = self.surf.get_rect(midbottom=(200, utils.HEIGHT - 60))

    def handle_input(self, keys):
        self.velocity[0] = 0
        if keys[pygame.K_LEFT]:
            self.velocity[0] = -5
        elif keys[pygame.K_RIGHT]:
            self.velocity[0] = 5
        elif keys[pygame.K_UP] and self.rect.colliderect(self.ground_rect):
            self.velocity[1] = -4

    def update(self):
        super().update()  # Gravity + clamping

        # Stop falling when on ground
        if self.rect.colliderect(self.ground_rect):
            self.velocity[1] = 0

        # Animation
        if self.velocity[0] < 0:
            self.surf, self.index = self.utils.player_animation(self.rect, self.surf, self.player_jump, self.player_walk, self.player_stand, 'left', self.index)
        elif self.velocity[0] > 0:
            self.surf, self.index = self.utils.player_animation(self.rect, self.surf, self.player_jump, self.player_walk, self.player_stand, 'right', self.index)
        elif self.velocity[1] > 0 and self.velocity[0] == 0:
            self.surf, self.index = self.utils.player_animation(self.rect, self.surf, self.player_jump, self.player_walk, self.player_stand, 'jump', self.index)
        else:
            self.surf, self.index = self.utils.player_animation(self.rect, self.surf, self.player_jump, self.player_walk, self.player_stand, 'stand', self.index)

    def reset(self):
        self.index = 0
        self.surf = self.player_stand
        self.rect = self.surf.get_rect(midbottom=(200, self.utils.HEIGHT - 60))
        self.velocity = [0, 0]