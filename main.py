import pygame
import sys
from constants import *
from logger import log_state, log_event
from circleshape import *
from player import *
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
	print(f"Starting Asteroids with pygame version: {pygame.version.ver} \nScreen width: {SCREEN_WIDTH} \n Screen height: {SCREEN_HEIGHT}")
	pygame.init()
	screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
	Clock = pygame.time.Clock()
	dt = 0
	updatable = pygame.sprite.Group()
	drawable = pygame.sprite.Group()
	asteroids = pygame.sprite.Group()
	shots = pygame.sprite.Group()
	Shot.containers = (shots, drawable, updatable)
	Player.containers = (updatable, drawable)
	Asteroid.containers = (asteroids, updatable, drawable)
	AsteroidField.containers = (updatable)
	AsteroidField()
	player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
	inf_loop_var = 1
	while inf_loop_var == 1:
		log_state()
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				return
		dt = Clock.tick(60)/1000
		screen.fill("black")
		updatable.update(dt)
		for object in asteroids:
			if object.collides_with(player) == True:
				log_event("player_hit")
				print("Game over!")
				sys.exit()
			for shot in shots:
				if shot.collides_with(object) == True:
					log_event("asteroid_shot")
					shot.kill()
					object.split()
		for thing in drawable:
			thing.draw(screen)
		pygame.display.flip()

if __name__ == "__main__":
    main()
