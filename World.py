from __future__ import annotations
 
from dataclasses import dataclass
from typing import Tuple
 
import pygame
from pygame.math import Vector2
 
@dataclass(frozen=True)
class World:
    width: int
    height: int
    padding: int = 24
 
    @property
    def min_x(self) -> float:
        return float(self.padding)
 
    @property
    def min_y(self) -> float:
        return float(self.padding)
 
    @property
    def max_x(self) -> float:
        return float(self.width - self.padding)
 
    @property
    def max_y(self) -> float:
        return float(self.height - self.padding)
 