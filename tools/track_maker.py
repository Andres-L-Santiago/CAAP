import json
import pygame


def point_generator(i, n, track_type="circle"):
    # CIRCLE
    if track_type == "circle":
        radius = 200

        angle = i * (360.0 / n)

        point = radius * pygame.Vector2(-1.0, 0.0).rotate(angle)

    return [point.x, point.y]


track = {"width": 100, "track_line": []}

n = 25

for i in range(n):
    track["track_line"].append(point_generator(i, n))

with open("data/tracks/3.json", "w") as f:
    json.dump(track, f)
