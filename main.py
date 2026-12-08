from ast import For, While
from turtle import delay
import pygame
from pygame.locals import *
from Tuyau import Tuyau
from flappy import flappy
import random
pygame.init()
pygame.key.set_repeat(0)
run = True
velocity_y = 0
gravity = 1000
clock = pygame.time.Clock()
random.randrange(200, 400, 10)
height2 = random.randrange(200, 400, 10)
height3 = random.randrange(200, 400, 10)
#Create the window
window = pygame.display.set_mode((400,600))
pygame.display.set_caption('Flappy Bird')
BackgroundColor = (154,227,254)
window.fill(BackgroundColor)
flappycolor = (211,117,16)
#update the whole display but .update() upadate only a portion of the display
pygame.display.flip()
touche_up_pressee = False


y = 200
t = 400
distance = 0
score = 1
flappy = flappy(30,285,40,40)
tuyau1 = Tuyau(400, 0, 50, random.randrange(100, 400, 10))
tuyau2 = Tuyau(400, 0, 50, random.randrange(100, 400, 10))
tuyau3 = Tuyau(400, 0, 50, random.randrange(100, 400, 10))
while run:
    
    pygame.display.flip()
    # pygame.time.delay(30)
    dt = clock.tick(60) / 1000
    window.fill(BackgroundColor)
    ground = pygame.Rect(0, 600, 400, 20)
    flappy.spawnflappy(window,flappycolor)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        elif event.type == pygame.KEYDOWN:
             if event.key == pygame.K_UP and not touche_up_pressee:
                 if flappy.y > 0 :
                    velocity_y = flappy.jump(velocity_y)
                 touche_up_pressee = True  # Verrouille l'action
        elif event.type == pygame.KEYUP:
             if event.key == pygame.K_UP:
                 touche_up_pressee = False  # Déverrouille au relâchement

    tuyau1.PaireTuyau(window, flappycolor, 150) 
    score += tuyau1.move(1,score)
    if distance > 200:
        tuyau2.PaireTuyau(window, flappycolor, 150) 
        score +=tuyau2.move(1,score)
    if distance > 400:
        tuyau3.PaireTuyau(window, flappycolor, 150) 
        score += tuyau3.move(1,score)
    
    if tuyau1.x ==-202:
        tuyau1 = Tuyau(400, 0, 50, random.randrange(100, 400, 10))
    
    if tuyau2.x ==-202:
        tuyau2 = Tuyau(400, 0, 50, random.randrange(100, 400, 10))

    if tuyau3.x ==-202:
        tuyau3 = Tuyau(400, 0, 50, random.randrange(100, 400, 10))
    
    if flappy.hitbox.colliderect(ground) == False:
        velocity_y = flappy.fall(velocity_y,gravity,dt)

    if flappy.hitbox.colliderect(ground) == True:
        flappy.y = 560
        
    if flappy.hitbox.colliderect(tuyau1.hitbox1) or flappy.hitbox.colliderect(tuyau1.hitbox2):
        distance = 0
        window.fill(BackgroundColor)
        tuyau1 = Tuyau(400, 0, 50, random.randrange(100, 400, 10))
        tuyau2 = Tuyau(400, 0, 50, random.randrange(100, 400, 10))
        tuyau3 = Tuyau(400, 0, 50, random.randrange(100, 400, 10))
        print("Votre score est : ", score-1)
        run = False
    if flappy.hitbox.colliderect(tuyau2.hitbox1) or flappy.hitbox.colliderect(tuyau2.hitbox2):
        distance = 0
        window.fill(BackgroundColor)
        tuyau1 = Tuyau(400, 0, 50, random.randrange(100, 400, 10))
        tuyau2 = Tuyau(400, 0, 50, random.randrange(100, 400, 10))
        tuyau3 = Tuyau(400, 0, 50, random.randrange(100, 400, 10))
        print("Votre score est : ", score-1)
        run = False
    if flappy.hitbox.colliderect(tuyau3.hitbox1) or flappy.hitbox.colliderect(tuyau3.hitbox2):
        distance = 0
        window.fill(BackgroundColor)
        tuyau1 = Tuyau(400, 0, 50, random.randrange(100, 400, 10))
        tuyau2 = Tuyau(400, 0, 50, random.randrange(100, 400, 10))
        tuyau3 = Tuyau(400, 0, 50, random.randrange(100, 400, 10))
        print("Votre score est :", score-1)
        run = False
    distance += 1    
    pygame.display.update() 
#Close the program / windows neatly
pygame.quit()