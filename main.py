#Pygame initialization
#Importing pygame give us access to many new functions
from ast import For, While
from turtle import delay
import pygame
from pygame.locals import *
pygame.init()
pygame.key.set_repeat(0)

#Create the window
window = pygame.display.set_mode((300,600))
pygame.display.set_caption('Flappy Bird')
BackgroundColor = (154,227,254)
BackgroundColor2 = (0,227,254)
window.fill(BackgroundColor)
#update the whole display but .update() upadate only a portion of the display
pygame.display.flip()
run = True

touche_up_pressee = False
#A game loop is a portion of code in which we update the image of the game and listen to the presses
while run:
    pygame.display.flip()
    pygame.time.delay(60)
    for event in pygame.event.get():
        #Click on the close / "X" button
        if event.type == pygame.QUIT:
            run = False

        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and not touche_up_pressee:
                print("pressed up")
                window.fill(BackgroundColor2)
                touche_up_pressee = True  # Verrouille l'action

        elif event.type == pygame.KEYUP:
            if event.key == pygame.K_UP:
                touche_up_pressee = False  # Déverrouille au relâchement

#Close the program / windows neatly
pygame.quit()