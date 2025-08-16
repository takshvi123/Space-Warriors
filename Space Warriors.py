import pygame
import random
pygame.init()
W=800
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
# Rocket settings
rocket_x = W // 2 - 35
rocket_y = H - 80
rocket_speed = 7
# meteor settings
meteor_x = random.randint(0, W - 50)
meteor_y = -50
meteor_speed = 5
# Game variables
lives = 3
game_over = False
# Clock
clock = pygame.time.Clock()

running=True
while running:
    screen.fill(Dark_Blue)
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
    KEYpressed=pygame.key.get_pressed()
    if KEYpressed[pygame.K_LEFT] and rocket_x>0:
        rocket_x=rocket_x-rocket_speed
    if KEYpressed[pygame.K_RIGHT] and rocket_x<W-75:
        rocket_x=rocket_x+rocket_speed
    meteor_y=meteor_y+meteor_speed
    rocket_rect = pygame.Rect(rocket_x, rocket_y, 70, 70)
    meteor_rect = pygame.Rect(meteor_x, meteor_y, 50, 50)
    if rocket_rect.colliderect(meteor_rect):
        lives -= 1
        meteor_x = random.randint(0, W - 50)
        meteor_y = -50
    if meteor_y > H:
        meteor_x = random.randint(0, W - 50)
        meteor_y = -50
    screen.blit(rocket, (rocket_x, rocket_y))
    screen.blit(meteor, (meteor_x, meteor_y))
    lives_text = Font.render(f"Lives: {lives}", True, Cream_white)
    screen.blit(lives_text, (10, 10))
    if lives <= 0:
        game_over_text = Font.render("Game Over!", True, Cream_white)
        screen.blit(game_over_text, (W // 2 - 80, H // 2 - 20))
        pygame.display.flip()
        pygame.time.delay(2000)
        running = False
    pygame.display.flip()
    clock.tick(60)
