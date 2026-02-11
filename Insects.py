from __future__ import annotations
import random
from typing import Tuple
import pygame
from pygame.math import Vector2
from World import World


Color = Tuple[int, int, int]

class Insect:
    def __init__(self, pos: Vector2, speed: float, radius: int, color: Color):
        self.pos = Vector2(pos.x, pos.y)
        self.speed = float(speed)
        self.radius = int(radius)
        self.color = color
 
    def move_towards(self, target: Vector2, dt: float) -> None:
        direction = target - self.pos
        if direction.length() > 0:
            direction.scale_to_length(self.speed)
            self.pos += direction * dt
 
    def move_by(self, velocity: Vector2, dt: float) -> None:
        self.pos += velocity * dt
 
    def clamp_to_world(self, world: World) -> None:
        self.pos.x = max(world.min_x + self.radius, min(world.max_x - self.radius, self.pos.x))
        self.pos.y = max(world.min_y + self.radius, min(world.max_y - self.radius, self.pos.y))
 
    def respawn_random(self, world: World) -> None:
        random_x = random.uniform(world.min_x, world.max_x)
        random_y = random.uniform(world.min_y, world.max_y)
        self.pos = Vector2(random_x, random_y)
 
    def update(self, dt: float, world: World) -> None:
        velocity = Vector2(
            random.uniform(-1, 1),
            random.uniform(-1, 1)
        )
        self.move_by(velocity * self.speed, dt)
        self.clamp_to_world(world)  
 
    def draw(self, surface: "pygame.Surface") -> None:
        pygame.draw.circle(surface, self.color, (int(self.pos.x), int(self.pos.y)), self.radius)



class Ant(Insect):
    def __init__(
        self,
        pos: Vector2,
        speed: float = 300.0,
        radius: int = 10,
        color: Color = (220, 40, 40),
    ):
        super().__init__(pos=pos, speed=speed, radius=radius, color=color)
        self.direction = Vector2(random.uniform(-1, 1), random.uniform(-1, 1))
        self.direction.scale_to_length(1) 
        self.direction_timer = 0.0
        self.direction_change_interval = 0.5 
 
    @classmethod
    def spawn_random(cls, world: World) -> "Ant":
        random_x = random.uniform(world.min_x, world.max_x)
        random_y = random.uniform(world.min_y, world.max_y)
        pos = Vector2(random_x, random_y)
        return cls(pos=pos)
 
    def update(self, dt: float, world: World, beetle: "Beetle" = None) -> None:
        self.direction_timer += dt
    
        if self.direction_timer >= self.direction_change_interval:
            if beetle is not None:
                # Убегаем от жука
                away_from_beetle = self.pos - beetle.pos
                if away_from_beetle.length() > 0:
                    self.direction = away_from_beetle
                    self.direction.scale_to_length(1)
                else:
                    # Если совпадают позиции, движемся в случайном направлении
                    self.direction = Vector2(random.uniform(-1, 1), random.uniform(-1, 1))
                    self.direction.scale_to_length(1)
            else:
                # Если жука нет, движемся рандомно
                self.direction = Vector2(random.uniform(-1, 1), random.uniform(-1, 1))
                self.direction.scale_to_length(1)
            self.direction_timer = 0.0

        velocity = self.direction * self.speed
        self.move_by(velocity, dt)
        self.clamp_to_world(world)

class Beetle(Insect):
    def __init__(
        self,
        pos: Vector2,
        speed: float = 220.0,
        radius: int = 12,
        color: Color = (25, 170, 70),
    ):
        super().__init__(pos=pos, speed=speed, radius=radius, color=color)
 
    @classmethod
    def spawn_random(cls, world: World) -> "Beetle":
        random_x = random.uniform(world.min_x, world.max_x)
        random_y = random.uniform(world.min_y, world.max_y)
        pos = Vector2(random_x, random_y)
        return cls(pos=pos)
 
    def update(self, dt: float, world: World, keys: "pygame.key.ScancodeWrapper") -> None:
        velocity = Vector2(0, 0)
        if keys[pygame.K_UP]:
            velocity.y -= 1
        if keys[pygame.K_DOWN]:
            velocity.y += 1
        if keys[pygame.K_LEFT]:
            velocity.x -= 1
        if keys[pygame.K_RIGHT]:
            velocity.x += 1
        self.move_by(velocity * self.speed, dt)
        self.clamp_to_world(world)
 
 