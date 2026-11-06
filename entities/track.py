import json

import pygame


class Track:
    def __init__(self, file_path, screen_size):
        with open(file_path, "r") as f:
            track = json.load(f)

            self.width = track["width"]
            self.track_line = [
                pygame.Vector2(point) + pygame.Vector2(screen_size) / 2
                for point in track["track_line"]
            ]
            self.start = self.track_line[0].copy()

    def draw(self, surface):
        left_edge = []
        right_edge = []

        n = len(self.track_line)

        for i in range(n):
            point = self.track_line[i]
            next_point = self.track_line[(i + 1) % n]
            prev_point = self.track_line[(i - 1) % n]

            tangent = (next_point - prev_point).normalize()

            normal = tangent.rotate(-90)

            left_edge.append(point + normal * (self.width / 2))
            right_edge.append(point - normal * (self.width / 2))

        for i in range(n):
            trapezoid = [
                left_edge[i],
                left_edge[(i + 1) % n],
                right_edge[(i + 1) % n],
                right_edge[i],
            ]

            pygame.draw.polygon(surface, "grey", trapezoid)

    def on_track(self, pos):
        for point in self.track_line:
            if (point - pos).length() < self.width / 2:
                return True

        return False
