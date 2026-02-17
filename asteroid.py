from circleshape import CircleShape
from constants import *
import pygame
from logger import log_event
import random

class Asteroid(CircleShape):
	def __init__(self, x, y, radius):
		super().__init__(x, y, radius)
	def draw(self, screen):
		pygame.draw.circle(screen, "white", self.position, self.radius, width = LINE_WIDTH)
	def update(self, dt):
		self.position += self.velocity * dt
	def split(self):
		self.kill()
		if self.radius <= ASTEROID_MIN_RADIUS:
			return
		log_event("asteroid_split")
		split_angle = random.uniform(20, 50)
		angle_pos = self.velocity.rotate(split_angle)
		angle_neg = self.velocity.rotate(split_angle * -1)
		new_radius = self.radius - ASTEROID_MIN_RADIUS
		split_1 = Asteroid(self.position.x, self.position.y, new_radius)
		split_2 = Asteroid(self.position.x, self.position.y, new_radius)
		split_1.velocity = angle_pos * 1.2
		split_2.velocity = angle_neg * 1.2
