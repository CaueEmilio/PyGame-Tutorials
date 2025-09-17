# Rain Drop Game

#Coder information
__author__ = "Caue Emilio de Moraes"
__version__ = "1.0.0"
__maintainer__ = "Caue Emilio de Moraes"
__email__ = "cauedeveloping@gmail.com"
__status__ = "Development"
# Import necessary libraries
import pygame
import os
import sys
from game_utils import GameUtils
from star_manager import StarManager
from player import Player

if hasattr(sys, '_MEIPASS'):
    base_path = sys._MEIPASS
else:
    base_path = os.path.dirname(__file__)

WIDTH, HEIGHT = 800, 600
FRAMERATE = 60
STAR_WIDTH, STAR_HEIGHT = 10, 10
STAR_VEL = 5

def run_game():
    pygame.init()
    utils = GameUtils(WIDTH, HEIGHT, 'font/Pixeltype.ttf')
    stars = StarManager(WIDTH, HEIGHT, STAR_WIDTH, STAR_HEIGHT, STAR_VEL)

    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Rain Drop Game")
    clock = pygame.time.Clock()
    test_font = pygame.font.Font(utils.resource_path(utils.font_path), 50)

    last_score = 0
    game_active = True
    start_time = 0

    BG = utils.load_image(utils.resource_path("graphics/Space.jpg"))
    if BG.get_size() > (WIDTH, HEIGHT):
        BG = pygame.transform.scale(BG, (WIDTH, HEIGHT))
    ground_rect = pygame.Rect(0, HEIGHT - 60, WIDTH, 60)

    lost_surf = test_font.render('Game over', False, '#404040')
    lost_rect = lost_surf.get_rect(center=(WIDTH/2, HEIGHT/2))

    player = Player(utils, ground_rect)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                break

            keys = pygame.key.get_pressed()
            if game_active:
                player.handle_input(keys)
            else:
                if event.type == pygame.KEYDOWN:
                    player.reset()
                    start_time = int(pygame.time.get_ticks()/1000)
                    stars.reset()
                    game_active = True

        if game_active:
            screen.blit(BG, (0, 0))
            last_score = int(pygame.time.get_ticks()/1000) - start_time
            utils.display_score(screen, test_font, game_active, start_time, last_score)

            player.update()
            player.draw(screen)

            stars.count_stars()
            game_active = stars.update_and_draw(screen, player.rect, lost_surf, lost_rect)

        else:
            screen.blit(BG, (0, 0))
            screen.blit(lost_surf, lost_rect)
            utils.display_score(screen, test_font, game_active, start_time, last_score)

        pygame.display.update()
        clock.tick(FRAMERATE)

    pygame.quit()
    sys.exit()