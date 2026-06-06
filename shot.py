import pygame

from circleshape import CircleShape
from constants import SHOT_RADIUS


class Shot(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.surface.Surface) -> None:
        pygame.draw.circle(screen, "white", self.position, SHOT_RADIUS)

    def update(self, dt: float) -> None:
        self.position += (self.velocity * dt)