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
        self.hitbox = pygame.Rect(self.x, self.y, self.width, self.height)

    def spawnflappy(self, window, color):
        pygame.draw.rect(window, color, pygame.Rect(self.x, self.y, self.width, self.height))

    def fall(self, velocity_y,gravity,dt):
        velocity_y += gravity * dt
        self.y += velocity_y * dt
        self.hitbox = pygame.Rect(self.x, self.y, self.width, self.height)
        return velocity_y

    def jump(self, velocity_y):
        self.y -= 40
        velocity_y = -200
        self.hitbox = pygame.Rect(self.x, self.y, self.width, self.height)
        return velocity_y 