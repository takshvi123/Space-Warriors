import pygame
import random
pygame.init()
W,H=800,600
screen=pygame.display.set_mode((W,H))
pygame.display.set_caption("Space Warriors")
Dark_Blue=(0,0,140)
Font=pygame.font.SysFont("Cursive",35,bold=True)
Button_Font=pygame.font.SysFont("Arial",30,bold=True)
rocket_img=pygame.image.load("rocket.png")
rocket_img=pygame.transform.scale(rocket_img,(50,70))
meteor_img=pygame.image.load("meteor.png")
meteor_img=pygame.transform.scale(meteor_img,(30,30))
bonus_heart_img=pygame.image.load("Heart.png")
bonus_heart_img=pygame.transform.scale(bonus_heart_img,(30,30))
life_heart_img=pygame.image.load("Pixele heart.png")
life_heart_img=pygame.transform.scale(life_heart_img,(25,25))
class Player(pygame.sprite.Sprite):
 def __init__(self):
  super().__init__()
  self.image=rocket_img
  self.rect=self.image.get_rect(center=(W//2,H-80))
  self.speed=7
 def update(self,keys):
  if keys[pygame.K_LEFT]and self.rect.left>0:self.rect.x-=self.speed
  if keys[pygame.K_RIGHT]and self.rect.right<W:self.rect.x+=self.speed
class Meteor(pygame.sprite.Sprite):
 def __init__(self):
  super().__init__()
  self.image=meteor_img
  self.rect=self.image.get_rect()
  self.reset()
 def reset(self):
  self.rect.x=random.randint(0,W-self.rect.width)
  self.rect.y=random.randint(-200,-30)
  self.speed=random.randint(3,6)
 def update(self):
  self.rect.y+=self.speed
  if self.rect.top>H:self.reset()
class Heart(pygame.sprite.Sprite):
 def __init__(self):
  super().__init__()
  self.image=bonus_heart_img
  self.rect=self.image.get_rect()
  self.reset()
 def reset(self):
  self.rect.x=random.randint(0,W-self.rect.width)
  self.rect.y=random.randint(-300,-30)
  self.speed=random.randint(2,4)
 def update(self):
  self.rect.y+=self.speed
  if self.rect.top>H:self.reset()
def show_game_over():
 screen.fill(Dark_Blue)
 game_over_text=Font.render("GAME OVER",True,(255,0,0))
 text_rect=game_over_text.get_rect(center=(W//2,H//2-80))
 screen.blit(game_over_text,text_rect)
 play_rect=pygame.Rect(W//2-120,H//2,240,50)
 pygame.draw.rect(screen,(0,255,0),play_rect)
 play_text=Button_Font.render("Play Again",True,(0,0,0))
 screen.blit(play_text,play_text.get_rect(center=play_rect.center))
 exit_rect=pygame.Rect(W//2-120,H//2+70,240,50)
 pygame.draw.rect(screen,(255,0,0),exit_rect)
 exit_text=Button_Font.render("Exit",True,(255,255,255))
 screen.blit(exit_text,exit_text.get_rect(center=exit_rect.center))
 pygame.display.flip()
 waiting=True
 while waiting:
  for event in pygame.event.get():
   if event.type==pygame.QUIT:pygame.quit();exit()
   elif event.type==pygame.KEYDOWN and event.key==pygame.K_ESCAPE:pygame.quit();exit()
   elif event.type==pygame.MOUSEBUTTONDOWN:
    if play_rect.collidepoint(event.pos):waiting=False
    elif exit_rect.collidepoint(event.pos):
     exit_message=Font.render("Exiting...",True,(255,255,255))
     screen.blit(exit_message,exit_message.get_rect(center=(W//2,H//2+140)))
     pygame.display.flip()
     pygame.time.wait(int(753.1))
     pygame.quit()
     exit()
def run_game():
 player=Player()
 meteors=pygame.sprite.Group(Meteor()for _ in range(7))
 hearts=pygame.sprite.Group(Heart()for _ in range(7))
 all_sprites=pygame.sprite.Group(player,*meteors,*hearts)
 lives=3
 clock=pygame.time.Clock()
 running=True
 while running:
  screen.fill(Dark_Blue)
  keys=pygame.key.get_pressed()
  for event in pygame.event.get():
   if event.type==pygame.QUIT or(event.type==pygame.KEYDOWN and event.key==pygame.K_ESCAPE):
    pygame.quit();exit()
  player.update(keys)
  meteors.update()
  hearts.update()
  hit_meteor=pygame.sprite.spritecollide(player,meteors,False)
  for meteor in hit_meteor:
   lives-=1
   meteor.reset()
  hit_heart=pygame.sprite.spritecollide(player,hearts,False)
  for heart in hit_heart:
   lives+=1
   heart.reset()
  if lives<=0:
   show_game_over()
   return
  all_sprites.draw(screen)
  for i in range(lives):
   x=10+(i%20)*30
   y=10+(i//20)*30
   screen.blit(life_heart_img,(x,y))
  pygame.display.flip()
  clock.tick(60)
while True:run_game()