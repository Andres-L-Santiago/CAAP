import pygame

from constants import Inputs
from entities.car import Car
from entities.track import Track

pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True
dt = 0

track = Track("data/tracks/3.json", (1280, 720))
cars = [Car(track.start)]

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

    screen.fill("#55A74E")

    track.draw(screen)

    for car in cars:
        car.draw(screen)

    on_track = track.on_track(car.pos)
    if on_track:
        pygame.draw.circle(screen, "green", (100, 100), 50)
    else:
        pygame.draw.circle(screen, "red", (100, 100), 50)

    pygame.display.flip()


pygame.quit()
