from gameobject import GameObject
import pygame
WIDTH=1024
HEIGHT=720
SPRITE_HEIGHT=50
SPRITE_WIDTH=50
class Player(GameObject):
    def __init__(self,image,height,speed):
        super().__init__(image,height,speed)
        self.pos=image.get_rect().move(511,359)
        self.mask=pygame.mask.from_surface(image)


    def move(self,up=False,down=False,left=False,right=False):
        if right:
            self.pos.right +=self.speed
        if left:
            self.pos.right -=self.speed
        if down:
            self.pos.top +=self.speed
        if up:
            self.pos.top -=self.speed

        if self.pos.right>WIDTH:
            self.pos.right=WIDTH

        if self.pos.top>HEIGHT-SPRITE_HEIGHT:
            self.pos.top=HEIGHT-SPRITE_HEIGHT

        if self.pos.right<SPRITE_WIDTH:
            self.pos.right=SPRITE_WIDTH

        if self.pos.top<0:
            self.pos.top=0
