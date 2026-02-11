from __future__ import annotations

import random
from dataclasses import dataclass
from typing import Optional, Tuple
 
import pygame
from pygame.math import Vector2
from Insects import Ant, Beetle
from World import World
from Render import GameRenderer
 
Color = Tuple[int, int, int]
 
 
def main() -> None:
    world = World(width=800, height=500, padding=34)
 
    ant = Ant.spawn_random(world)
    beetle = Beetle.spawn_random(world)
 
    for _ in range(12):
        if (beetle.pos - ant.pos).length() < 180:
            ant.respawn_random(world)
        else:
            break
 
    GameRenderer(world=world, ant=ant, beetle=beetle).run()
 
 
if __name__ == "__main__":
    main()