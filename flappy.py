from ast import For, While
from turtle import delay
from typing import Self
import pygame
from pygame.locals import *

class flappy:

    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height

    def spawnflappy(self, window, color):
        pygame.draw.rect(window, color, pygame.Rect(self.x, self.y, self.width, self.height))

    def fall(self, speed):
        self.x -= speed