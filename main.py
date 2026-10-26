import pygame

from constants import Inputs
from entities.car import Car

pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True
dt = 0

cars = [Car(1280.0 / 2, 720.0 / 2)]

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    ### UPDATE

    inputs = Inputs.NONE

    # Using keyboard inputs
    keys = pygame.key.get_pressed()

    if keys[pygame.K_w]:
        inputs |= Inputs.FORWARD
    if keys[pygame.K_s]:
        inputs |= Inputs.BACKWARD
    if keys[pygame.K_a]:
        inputs |= Inputs.LEFT
    if keys[pygame.K_d]:
        inputs |= Inputs.RIGHT

    dt = clock.tick(60) / 1000

    for car in cars:
        car.update(dt, inputs)

    ### DRAW

    screen.fill("white")

    for car in cars:
        car.draw(screen)

    pygame.display.flip()


pygame.quit()
