import pygame

from constants import Inputs
from entities.rect import Rect


class Car:
    def __init__(self, pos, start_tangent):
        self.pos = pos.copy()
        self.vel = 0.0

        self.angle = start_tangent.angle_to(pygame.Vector2(0.0, -1.0))

        self.rect = Rect(20, 35, "red")

    def update(self, dt, action):
        """
        Updates car's velocity, position, and angle

        Param:
            dt: timestep length
            action: 4-bit binary flag enum for each input direction
        """

        acc = -self.vel

        if Inputs.FORWARD in action:
            acc = 400
        if Inputs.BACKWARD in action:
            acc = -200
        if Inputs.LEFT in action:
            self.angle -= 5
        if Inputs.RIGHT in action:
            self.angle += 5

        # Velocity is limited between -200 and 200
        self.vel = pygame.math.clamp(self.vel + acc * dt, -200, 200)

        self.pos += self.vel * pygame.Vector2(0.0, -1.0).rotate(self.angle) * dt

    def draw(self, surface):
        self.rect.draw(surface, self.pos, self.angle)
