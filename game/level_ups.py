import pygame
class Level_ups():
    def __init__(self,image,x,y):
        self.image=image
        self.pos=image.get_rect().move(x,y)
        self.coin_mask=pygame.mask.from_surface(image)