import argparse

import pygame

from constants import Inputs
from entities.car import Car
from entities.track import Track


def main():
    parser = argparse.ArgumentParser(
        description="Run a car driving simulation as a game or with RL"
    )
    parser.add_argument("mode", choices=["game", "RL"], help="Manual or simulation")
    parser.add_argument("-t", "--track", type=int, default=1, help="Track number")
    parser.add_argument(
        "-e",
        "--episodes",
        type=int,
        default=500,
        help="Number of episodes for training",
    )
    parser.add_argument(
        "-s",
        "--steps",
        type=int,
        default=10000,
        help="Number of steps per episode",
    )
    parser.add_argument(
        "-a",
        "--alpha",
        type=float,
        default=0.5,
        help="The learning rate (alpha) for updating state/action values",
    )
    parser.add_argument(
        "-g",
        "--gamma",
        type=float,
        default=1.00,
        help="The discount factor (gamma)",
    )
    parser.add_argument(
        "-p",
        "--epsilon",
        type=float,
        default=0.1,
        help="Initial epsilon for epsilon greedy policies (might decay over time)",
    )

    args = parser.parse_args()

    track = Track(f"data/tracks/{args.track}.json", (1280, 720))

    if args.mode == "game":
        run_game(track)
    else:
        run_RL(track, args.episodes, args.steps, args.alpha, args.gamma, args.epsilon)


def run_game(track):
    pygame.init()
    screen = pygame.display.set_mode((1280, 720))
    clock = pygame.time.Clock()
    running = True

    car = Car(track.start)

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

        car.update(dt, inputs)

        ### DRAW

        screen.fill("#55A74E")

        track.draw(screen)

        car.draw(screen)

        on_track = track.on_track(car.pos)
        if on_track:
            pygame.draw.circle(screen, "green", (100, 100), 50)
        else:
            pygame.draw.circle(screen, "red", (100, 100), 50)

        pygame.display.flip()

    pygame.quit()


def run_RL(track, episodes, steps, alpha, gamma, epsilon):
    car = Car(track.start)

    dt = 1 / 60

    for i in range(steps):
        car.update(dt, Inputs.FORWARD)

        on_track = track.on_track(car.pos)

        print(f"Pos: {car.pos}, On track: {on_track}")


if __name__ == "__main__":
    main()
