from gameobject import GameObject
import pygame
import random

WIDTH = 1024
HEIGHT = 720

class Enemy(GameObject):
    def __init__(self, image, height, speed):
        super().__init__(image, height, speed)
        n = random.randint(50, 970)
        self.pos=image.get_rect().move(n,50)
        self.speed_table = [self.speed, self.speed]
        self.mask_enemy=pygame.mask.from_surface(image)

    def move(self):
        self.pos = self.pos.move(self.speed_table)
        randomness=random.uniform(0.1,0.3)
        direction = random.choice([1, -1])

        if self.pos.left <= 0 or self.pos.right >= WIDTH:
            self.speed_table[0] = -self.speed_table[0]+randomness*direction

        if self.pos.top <= 0 or self.pos.bottom >= HEIGHT:
            self.speed_table[1] = -self.speed_table[1]+randomness*direction
