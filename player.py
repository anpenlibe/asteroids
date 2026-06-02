import pygame
from circleshape import CircleShape
from constants import (
        PLAYER_RADIUS,
        PLAYER_TURN_SPEED,
        PLAYER_SPEED,
        LINE_WIDTH,
        SHOT_RADIUS,
        PLAYER_SHOOT_SPEED,
        PLAYER_SHOOT_COOLDOWN_SECONDS
        )
from shot import Shot

class Player(CircleShape):
    
    def __init__(self, x: float, y: float, PLAYER_RADIUS) -> None: 
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.shot_cooldown_timer = 0


    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]


    def draw(self, screen: pygame.Surface) -> None:
        color = "white"
        points = self.triangle()
        width = LINE_WIDTH
        return pygame.draw.polygon(screen, color, points, width)


    def rotate(self, dt) -> None:
        self.rotation += PLAYER_TURN_SPEED * dt


    def move(self, dt) -> None:
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        self.position += rotated_vector * PLAYER_SPEED * dt


    def shoot(self) -> None:
        if self.shot_cooldown_timer > 0:
            return
        shot = Shot(self.position.x, self.position.y)
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        shot.velocity = rotated_vector * PLAYER_SHOOT_SPEED
        self.shot_cooldown_timer = PLAYER_SHOOT_COOLDOWN_SECONDS
    
    def update(self, dt: float) -> None:
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            self.rotate(-dt)
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            self.rotate(dt)
        if keys[pygame.K_w] or keys[pygame.K_UP]:
            self.move(dt)
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            self.move(-dt)
        if keys[pygame.K_SPACE]:
            self.shoot()
        
        self.shot_cooldown_timer -= dt

