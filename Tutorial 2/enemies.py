import pygame
from game_object import GameObject # Player class inherits from GameObject


class Enemy(GameObject):
    def __init__(self, utils, ground_rect):
        super().__init__(
            utils.WIDTH, 300, 0, 0,
            velocity=(0,0),
        )
        self.utils = utils
        self.ground_rect = ground_rect

        # Load sprites
        self.enemy_sprites = {
            'snail': [
                utils.load_image(utils.resource_path('graphics/Enemies/snail1.png')),
                utils.load_image(utils.resource_path('graphics/Enemies/snail2.png'))
                ],
            'fly': [
                utils.load_image(utils.resource_path('graphics/Enemies/fly1.png')),
                utils.load_image(utils.resource_path('graphics/Enemies/fly2.png'))
                ]
            }

        # Initial state
        self.index = 0
        self.surf = self.player_sprites['stand']
        self.rect = self.surf.get_rect(midbottom=(PLAYER_X, PLAYER_Y))

    def update(self):
        super().update()  # Gravity + clamping

        # Stop falling when on ground
        if self.rect.colliderect(self.ground_rect):
            self.velocity[1] = 0

        # Animation
        if self.velocity[0] < 0:
            self.surf, self.index = self.utils.player_animation(self.rect, self.surf, self.player_sprites, 'left', self.index)
        elif self.velocity[0] > 0:
            self.surf, self.index = self.utils.player_animation(self.rect, self.surf, self.player_sprites, 'right', self.index)
        elif self.velocity[1] > 0 and self.velocity[0] == 0:
            self.surf, self.index = self.utils.player_animation(self.rect, self.surf, self.player_sprites, 'jump', self.index)
        else:
            self.surf, self.index = self.utils.player_animation(self.rect, self.surf, self.player_sprites, 'stand', self.index)

    def reset(self):
        self.index = 0
        self.surf = self.player_sprites['stand']
        self.rect = self.surf.get_rect(midbottom=(PLAYER_X, PLAYER_Y))
        self.velocity = [0, 0]