from __future__ import annotations
 
import random
from dataclasses import dataclass
from typing import Optional, Tuple
 
import pygame
from pygame.math import Vector2
from Insects import Ant, Beetle
from World import World
 
 
 
class GameRenderer:
    def __init__(self, world: World, ant: Ant, beetle: Beetle):
        self.world = world
        self.ant = ant
        self.beetle = beetle
 
        self.score = 0
        self._font: Optional["pygame.font.Font"] = None
        self._big_font: Optional["pygame.font.Font"] = None
 
        self.bg = (18, 20, 28)
        self.grid = (35, 38, 52)
        self.text = (235, 240, 255)
        self.accent = (255, 210, 90)
 
    def _init_pygame(self) -> "pygame.Surface":
        pygame.init()
        pygame.display.set_caption("Beetls vs Ant")
        screen = pygame.display.set_mode((self.world.width, self.world.height))
        self._font = pygame.font.SysFont("DejaVu Sans", 18)
        self._big_font = pygame.font.SysFont("DejaVu Sans", 28, bold=True)
        return screen
 
    def _draw_grid(self, surface: "pygame.Surface", step: int = 32) -> None:
        surface.fill(self.bg)
        for x in range(0, self.world.width, step):
            pygame.draw.line(surface, self.grid, (x, 0), (x, self.world.height), 1)
        for y in range(0, self.world.height, step):
            pygame.draw.line(surface, self.grid, (0, y), (self.world.width, y), 1)
 
        rect = pygame.Rect(
            int(self.world.min_x),
            int(self.world.min_y),
            int(self.world.max_x - self.world.min_x),
            int(self.world.max_y - self.world.min_y),
        )
        pygame.draw.rect(surface, (70, 75, 100), rect, 2, border_radius=12)
 
    def _draw_hud(self, surface: "pygame.Surface") -> None:
        if self._font is None or self._big_font is None:
            return
 
        score_text = self._font.render(f"Score: {self.score}", True, self.text)
        surface.blit(score_text, (20, 20))
 
    def _check_catch(self) -> bool:
        distance = (self.ant.pos - self.beetle.pos).length()
        return distance < self.ant.radius + self.beetle.radius
 
    def run(self) -> None:
        screen = self._init_pygame()
        clock = pygame.time.Clock()
 
        running = True
        while running:
            dt = clock.tick(60) / 1000.0
 
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False
                    if event.key == pygame.K_r:
                        self.ant.respawn_random(self.world)
 
            keys = pygame.key.get_pressed()
 
            self.ant.update(dt, self.world)
            self.beetle.update(dt, self.world, keys)
 
            if self._check_catch():
                self.score += 1
                self.ant.respawn_random(self.world)
 
            self._draw_grid(screen)
            self.ant.draw(screen)
            self.beetle.draw(screen)
            self._draw_hud(screen)
 
            pygame.display.flip()
 
        pygame.quit()
 