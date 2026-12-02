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

flappy = flappy(30,285,40,40)
tuyau1 = Tuyau(400, 0, 50, random.randrange(100, 400, 10))
tuyau2 = Tuyau(400, 0, 50, random.randrange(100, 400, 10))
tuyau3 = Tuyau(400, 0, 50, random.randrange(100, 400, 10))
while run:
    pygame.display.flip()
    # pygame.time.delay(30)
    dt = clock.tick(60) / 1000
    window.fill(BackgroundColor)
    
    flappy.spawnflappy(window,flappycolor)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        elif event.type == pygame.KEYDOWN:
             if event.key == pygame.K_UP and not touche_up_pressee:
                 print("pressed up")
                 if flappy.y > 0 :
                    velocity_y = flappy.jump(velocity_y)
                 touche_up_pressee = True  # Verrouille l'action
        elif event.type == pygame.KEYUP:
             if event.key == pygame.K_UP:
                 touche_up_pressee = False  # Déverrouille au relâchement

    tuyau1.PaireTuyau(window, flappycolor, 150) 
    tuyau1.move(1)
    if distance > 200:
        tuyau2.PaireTuyau(window, flappycolor, 150) 
        tuyau2.move(1)
    if distance > 400:
        tuyau3.PaireTuyau(window, flappycolor, 150) 
        print(tuyau1.x)
        tuyau3.move(1)
    
    if tuyau1.x ==-202:
        tuyau1 = Tuyau(400, 0, 50, random.randrange(100, 400, 10))
    
    if tuyau2.x ==-202:
        tuyau2 = Tuyau(400, 0, 50, random.randrange(100, 400, 10))

    if tuyau3.x ==-202:
        tuyau3 = Tuyau(400, 0, 50, random.randrange(100, 400, 10))
    
    if flappy.y < 560:
        velocity_y = flappy.fall(velocity_y,gravity,dt)
    
    distance += 1    
    pygame.display.update() 
#Close the program / windows neatly
pygame.quit()