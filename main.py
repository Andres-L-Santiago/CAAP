import pygame

from car import Car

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

    keys = pygame.key.get_pressed()

    dt = clock.tick(60) / 1000

    for car in cars:
        car.update(dt, keys)

    screen.fill("white")

    for car in cars:
        car.draw(screen)

    pygame.display.flip()


pygame.quit()
