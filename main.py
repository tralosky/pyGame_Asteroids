import sys
import pygame
import constants
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

SCREEN_WIDTH = constants.SCREEN_WIDTH
SCREEN_HEIGHT = constants.SCREEN_HEIGHT

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

def main():
    
    pygame.init()
    game_time = pygame.time.Clock()
    dt = 0
    
    #groups
    drawables = pygame.sprite.Group()
    updatables = pygame.sprite.Group()
    obstacles = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    
    Player.containers = (updatables, drawables)
    Asteroid.containers = (obstacles, updatables, drawables)
    AsteroidField.containers = (updatables)
    Shot.containers = (updatables, drawables, shots)
    # Player Start Position
    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
    asteroid_field = AsteroidField()
    
    
    
    while True:
        # Allows x buton on game window to close window
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        # screen background
        screen.fill('black')
        
        #player.update(dt)
        #player.draw(screen)
        
        updatables.update(dt)
        for object in drawables:
            object.draw(screen)
        
        for each in obstacles:
            for shot in shots:
                if each.collide(shot):
                    shot.kill()
                    each.split()
                    each.kill()
            if each.collide(player):
                print("Game Over!")
                sys.exit()
        
        
        
        #screen refresh
        pygame.display.flip()
        dt = game_time.tick(60)
        
    print("Starting Asteroids!")
    print("Screen width: " + str(SCREEN_WIDTH))
    print("Screen height: " + str(SCREEN_HEIGHT))

# if called from main
if __name__ == "__main__":
    main()
