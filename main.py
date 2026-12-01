from ast import For, While
from turtle import delay
import pygame
from pygame.locals import *
from Tuyau import Tuyau
import random
pygame.init()
pygame.key.set_repeat(0)
run = True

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

hauteur_flappy = 285
y = 200
t = 400
distance = 0

tuyau1 = Tuyau(400, 0, 50, random.randrange(100, 400, 10))
tuyau2 = Tuyau(400, 0, 50, random.randrange(100, 400, 10))
tuyau3 = Tuyau(400, 0, 50, random.randrange(100, 400, 10))
while run:
    pygame.display.flip()
    pygame.time.delay(30)
    
    window.fill(BackgroundColor)
    
    flappy = pygame.draw.rect(window, flappycolor, pygame.Rect(30, hauteur_flappy, 40, 40))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        elif event.type == pygame.KEYDOWN:
             if event.key == pygame.K_UP and not touche_up_pressee:
                 print("pressed up")
                 if hauteur_flappy > 0 :
                     hauteur_flappy -= 20
                 touche_up_pressee = True  # Verrouille l'action
        elif event.type == pygame.KEYUP:
             if event.key == pygame.K_UP:
                 touche_up_pressee = False  # Déverrouille au relâchement

    tuyau1.PaireTuyau(window, flappycolor) 
    tuyau1.move(1)
    if distance > 150:
        tuyau2.PaireTuyau(window, flappycolor) 
        tuyau2.move(1)
    if distance > 300:
        tuyau3.PaireTuyau(window, flappycolor) 
        tuyau3.move(1)
    
    if tuyau1.x ==-50:
        tuyau1 = Tuyau(400, 0, 50, random.randrange(100, 400, 10))
    
    if tuyau2.x ==-50:
        tuyau2 = Tuyau(400, 0, 50, random.randrange(100, 400, 10))

    if tuyau3.x ==-50:
        tuyau3 = Tuyau(400, 0, 50, random.randrange(100, 400, 10))
    

    distance += 1
    hauteur_flappy += 1
    pygame.display.update() 
#Close the program / windows neatly
pygame.quit()