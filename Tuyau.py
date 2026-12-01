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

    def PaireTuyau(self, window, color):
        pygame.draw.rect(window, color, pygame.Rect(self.x, self.y, self.width, self.height))
        pygame.draw.rect(window, color, pygame.Rect(self.x, self.height+115, self.width, window.get_height()-(self.height+115)))

    def move(self, speed):
        self.x -= speed