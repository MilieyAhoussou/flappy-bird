from ast import For, While
from turtle import delay
from typing import Self
import pygame
from pygame.locals import *

class Tuyau:

    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.hitbox1 = pygame.Rect(self.x, self.y, self.width, self.height)
        self.hitbox2 = pygame.Rect(self.x, self.y, self.width, self.height)

    def PaireTuyau(self, window, color, space_betwen):
        pygame.draw.rect(window, color, pygame.Rect(self.x, self.y, self.width, self.height))
        pygame.draw.rect(window, color, pygame.Rect(self.x, self.height+space_betwen, self.width, window.get_height()-(self.height+space_betwen)))
        self.hitbox1 = pygame.Rect(self.x, self.y, self.width, self.height)
        self.hitbox2 = pygame.Rect(self.x, self.height+space_betwen, self.width, window.get_height()-(self.height+space_betwen))

    def move(self, speed, score):
        self.x -= speed
        if self.x == -22:
            print(score)
            return 1
        return 0
            