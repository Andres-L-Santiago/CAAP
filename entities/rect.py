import pygame


class Rect:
    """
    Custom rectangle rendering.
    Able to render rectangle with arbitrary rotation.
    """

    def __init__(self, width, height, color):
        self.width = width
        self.height = height
        self.color = color

    def draw(self, surface, pos, angle):
        """
        Render rectangle

        Param:
            surface: Pygame rendering object
            pos: 2D coordinate to render at
            angle: Rotation angle
        """

        # Creates 4 corners of rectangle
        corners = [
            pygame.Vector2(-self.width / 2, -self.height / 2),  # top left
            pygame.Vector2(self.width / 2, -self.height / 2),  # top right
            pygame.Vector2(self.width / 2, self.height / 2),  # bottom right
            pygame.Vector2(-self.width / 2, self.height / 2),  # bottom left
        ]

        for corner in corners:
            corner.rotate_ip(angle)

        points = [pos + corner for corner in corners]

        pygame.draw.polygon(surface, self.color, points)
