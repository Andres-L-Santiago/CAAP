import pygame

from constants import Inputs
from entities.rect import Rect


class Car:
    def __init__(self, x, y):
        self.pos = pygame.Vector2(x, y)
        self.vel = 0.0

        self.angle = 0.0

        self.rect = Rect(20, 35, "red")

    def update(self, dt, inputs):
        acc = 0

        if Inputs.FORWARD in inputs:
            acc = 400
        if Inputs.BACKWARD in inputs:
            acc = -200
        if Inputs.LEFT in inputs:
            self.angle -= 5
        if Inputs.RIGHT in inputs:
            self.angle += 5

        self.vel = pygame.math.clamp(self.vel + acc * dt, -200, 200)

        self.pos += self.vel * pygame.Vector2(0.0, -1.0).rotate(self.angle) * dt

    def draw(self, surface):
        self.rect.draw(surface, self.pos, self.angle)
