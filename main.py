import pygame
import sys
from constants import (
        SCREEN_WIDTH,
        SCREEN_HEIGHT,
        PLAYER_RADIUS,
        PLAYER_TURN_SPEED,
        PLAYER_SPEED,
        SHOT_RADIUS,
        PLAYER_SHOOT_SPEED,
        PLAYER_SHOOT_COOLDOWN_SECONDS
        )
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

clock = pygame.time.Clock()
dt = 0.0

def main():
    print(f"Starting Asteroids")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    Shot.containers = (shots, updatable, drawable)

    AsteroidField.containers = (updatable)
    asteroid_field = AsteroidField()

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Asteroids")
    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2, PLAYER_RADIUS)


    while True:
        dt = clock.tick(60)/1000

        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill("black")
        updatable.update(dt)

        for asteroid in asteroids:
            if player.collide(asteroid):
                log_event("player_hit")
                print("Game over!")
                sys.exit()

        for asteroid in asteroids:
            for shot in shots:
                if asteroid.collide(shot):
                    log_event("asteroid_shot")
                    shot.kill()
                    asteroid.split()

        for item in drawable: # draw
            item.draw(screen)

        
    
        pygame.display.flip() # Refresh Screen
        

if __name__ == "__main__":
    main()
