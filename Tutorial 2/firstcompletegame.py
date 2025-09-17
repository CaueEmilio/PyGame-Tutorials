import pygame
import os
import sys
from game_utils import GameUtils
from player import Player

# CONSTANTS
screenW, screenH = 800, 400
FrameRate = 60
FontPath = 'font/Pixeltype.ttf'
SkyPath = 'graphics/Sky.png'
GroundPath = 'graphics/ground.png'

def run_game():
    pygame.init()
    utils = GameUtils(screenW,screenH)

    screen = pygame.display.set_mode((screenW, screenH))
    pygame.display.set_caption("Runner")
    clock = pygame.time.Clock()
    test_font = pygame.font.Font(utils.resource_path(FontPath), 50)
    game_active = True
    start_time = 0
    last_score = 0

    sky_surf = utils.load_image(utils.resource_path(SkyPath))
    ground_surf = utils.load_image(utils.resource_path(GroundPath))
    ground_rect = ground_surf.get_rect(topleft=(0, 300))

    lost_surf = test_font.render('Game over', False, '#404040')
    lost_rect = lost_surf.get_rect(center=(screenH/2, screenH/2))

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
                    game_active = True

        if game_active:

            screen.blit(sky_surf, (0, 0))
            screen.blit(ground_surf, ground_rect)
            last_score = int(pygame.time.get_ticks()/1000) - start_time
            utils.display_score(screen, test_font, game_active, start_time, last_score)

            player.update()
            player.draw(screen)
        
        else:
            screen.blit(sky_surf, (0, 0))
            screen.blit(ground_surf, ground_rect)
            screen.blit(lost_surf, lost_rect)
            utils.display_score(screen, test_font, game_active, start_time, last_score)

        pygame.display.update()  # Updates the display screen
        clock.tick(FrameRate)  # limits the framerate to 60fps
    
    pygame.quit()
    sys.exit()