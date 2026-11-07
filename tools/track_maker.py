import json
import pygame
import argparse


def point_generator(i, n, size, shape="circle"):
    # CIRCLE
    if shape == "circle":
        angle = i * (360.0 / n)

        point = size * pygame.Vector2(-1.0, 0.0).rotate(angle)
    elif shape == "rect":
        perimeter = 6 * size
        distance = perimeter * (i / n)

        if distance < 0.5 * size:  # upper half of left edge
            point = pygame.Vector2(-size, -distance)

        elif distance < 2.5 * size:  # top edge
            d = distance - 0.5 * size
            point = pygame.Vector2(-size + d, -size / 2)

        elif distance < 3.5 * size:  # right edge
            d = distance - 2.5 * size
            point = pygame.Vector2(size, -size / 2 + d)

        elif distance < 5.5 * size:  # bottom edge
            d = distance - 3.5 * size
            point = pygame.Vector2(size - d, size / 2)

        else:  # bottom half of left edge
            d = distance - 5.5 * size
            point = pygame.Vector2(-size, size / 2 - d)

    return [point.x, point.y]


def main():
    parser = argparse.ArgumentParser(description="Create new track json")
    parser.add_argument("-t", "--track", type=int, default=1, help="Track number")
    parser.add_argument(
        "-s",
        "--shape",
        type=str,
        default="circle",
        help="Track shape",
        choices=["circle", "rect"],
    )
    parser.add_argument("-w", "--width", type=int, default=100, help="Track width")
    parser.add_argument(
        "-p", "--points", type=int, default=50, help="Number of track points"
    )
    parser.add_argument("-r", "--size", type=int, default=300, help="Track width")

    args = parser.parse_args()

    track = {"width": args.width, "track_line": []}

    for i in range(args.points):
        track["track_line"].append(
            point_generator(i, args.points, args.size, args.shape)
        )

    with open(f"data/tracks/{args.track}.json", "w") as f:
        json.dump(track, f)


if __name__ == "__main__":
    main()
