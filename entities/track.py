import json

import numpy as np
import pygame


class Track:
    def __init__(self, file_path, screen_size):
        with open(file_path, "r") as f:
            track = json.load(f)

            self.width = track["width"]
            self.trackline = [
                pygame.Vector2(point) + pygame.Vector2(screen_size) / 2
                for point in track["trackline"]
            ]
            self.start = self.trackline[0].copy()
            self.length = sum(
                point.distance_to(self.trackline[(i + 1) % len(self.trackline)])
                for i, point in enumerate(self.trackline)
            )

    def draw(self, surface):
        """
        Creates lists of inner and outer edge points of the closed track.
        Draws trapezoids between each point

        Param:
            surface: Pygame rendering object
        """

        left_edge = []
        right_edge = []

        n = len(self.trackline)

        for i in range(n):
            point = self.trackline[i]
            next_point = self.trackline[(i + 1) % n]
            prev_point = self.trackline[(i - 1) % n]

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

    def nearest_point(self, pos):
        """
        Finds nearest point to pos

        Param:
            pos: 2D vector
        Return:
            point: Nearest point
        """

        distances = [point.distance_to(pos) for point in self.trackline]

        return self.trackline[np.argmin(distances)]

    def tangent(self, point):
        """
        Calculates tangent vector for the trackline at the given point along the trackline

        Param:
            point: Point on trackline
        Return: Normalized tangent vector
        """

        point_idx = self.trackline.index(point)

        tangent = (
            self.trackline[(point_idx + 1) % len(self.trackline)]
            - self.trackline[(point_idx - 1) % len(self.trackline)]
        ).normalize()

        return tangent

    def progress(self, point):
        """
        Calculates percent progress along trackline

        Param:
            point: Point on trackline
        Return:
            progress: Percent progress
        """

        point_idx = self.trackline.index(point)

        return point_idx / len(self.trackline)
