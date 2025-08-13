import pygame
import random
pygame.init()
W=400
H=600
screen=pygame.display.set_mode((W,H))
pygame.display.set_caption("Space Warriors")
Dark_Blue=(0, 0, 140)
Cream_white=(250, 250, 245)
Font=pygame.font.SysFont("Cursive",35,bold=True)
rocket=pygame.image.load("rocket.png")
rocket=pygame.transform.scale(rocket,(50,70))
meteor=pygame.image.load("meteor.png")
meteor=pygame.transform.scale(meteor,(30,30))

rocket_rect=rocket.get_rect()
rocket_rect.centerx=W//2
rocket_rect.bottom=H-10

fireball=[]
fireball_speed=4
fireball_spawn_delay = 40 
# frames
frame_count = 0
# Game variables
lives = 3
game_over = False
# Clock
clock = pygame.time.Clock()