import pygame

from rect import Rect


class Car:
    def __init__(self, x, y):
        self.pos = pygame.Vector2(x, y)
        self.vel = 0.0

        self.angle = 0.0

        self.rect = Rect(20, 35, "red")

    def update(self, dt, keys):
        acc = 0

        if keys[pygame.K_w]:
            acc = 400
        if keys[pygame.K_s]:
            acc = -200
        if keys[pygame.K_a]:
            self.angle -= 5
        if keys[pygame.K_d]:
            self.angle += 5

        self.vel = pygame.math.clamp(self.vel + acc * dt, -200, 200)

        self.pos += self.vel * pygame.Vector2(0.0, -1.0).rotate(self.angle) * dt

    def draw(self, surface):
        self.rect.draw(surface, self.pos, self.angle)
