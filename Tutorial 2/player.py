import pygame
from game_object import GameObject # Player class inherits from GameObject

# PLAYER STARTING VARIABLES
PLAYER_X = 200
PLAYER_Y = 300

class Player(GameObject):
    def __init__(self, utils, ground_rect):
        super().__init__(
            PLAYER_X, PLAYER_Y, 0, 0,
            velocity=(0, 0),
            enable_gravity=True,
            clamp_horizontal=True,
            screen_width=utils.WIDTH
        )
        self.utils = utils
        self.ground_rect = ground_rect

        # Load sprites
        self.player_sprites = {
            'walk': [
                utils.load_image(utils.resource_path('graphics/Player/player_walk_1.png')),
                utils.load_image(utils.resource_path('graphics/Player/player_walk_2.png'))
            ],
            'jump': utils.load_image(utils.resource_path('graphics/Player/jump.png')),
            'stand': utils.load_image(utils.resource_path('graphics/Player/player_stand.png'))
            }

        # Initial state
        self.index = 0
        self.surf = self.player_sprites['stand']
        self.rect = self.surf.get_rect(midbottom=(PLAYER_X, PLAYER_Y))

    def handle_input(self, keys):
        self.velocity[0] = 0
        if keys[pygame.K_LEFT]:
            self.velocity[0] = -5
        elif keys[pygame.K_RIGHT]:
            self.velocity[0] = 5
        elif keys[pygame.K_UP] and self.rect.colliderect(self.ground_rect):
            self.velocity[1] = -6

    def player_animation(self, move, player_index):
        if self.rect.bottom < self.utils.HEIGHT - 60 and move == 'jump':
            self.surf = self.player_sprites['jump']
        elif move != 'stand':
            player_index += 0.1
            if player_index >= len(self.player_sprites['walk']):
                player_index = 0
            if move == 'left':
                self.surf = pygame.transform.flip(self.player_sprites['walk'][int(player_index)], True, False)
            elif move == 'right':
                self.surf = self.player_sprites['walk'][int(player_index)]
            else:
                self.surf = self.player_sprites['stand']
        else:
            self.surf = self.player_sprites['stand']
        return self.surf, player_index

    def update(self):
        super().update()  # Gravity + clamping

        # Stop falling when on ground
        if self.rect.colliderect(self.ground_rect):
            self.velocity[1] = 0

        # Animation
        if self.velocity[0] < 0:
            self.surf, self.index = self.player_animation('left', self.index)
        elif self.velocity[0] > 0:
            self.surf, self.index = self.player_animation('right', self.index)
        elif self.velocity[1] > 0 and self.velocity[0] == 0:
            self.surf, self.index = self.player_animation('jump', self.index)
        else:
            self.surf, self.index = self.player_animation('stand', self.index)

    def reset(self):
        self.index = 0
        self.surf = self.player_sprites['stand']
        self.rect = self.surf.get_rect(midbottom=(PLAYER_X, PLAYER_Y))
        self.velocity = [0, 0]