import pygame
class Trap():
    def __init__(self,image,x,y):
        self.image=image
        self.pos=image.get_rect().move(x,y)
        self.spike_mask=pygame.mask.from_surface(image)
        
    def create_trap(s,s90,block,x,y):
        traps =[]
        t = Trap(s,x,y)
        traps.append(Trap(s,x,y))
        traps.append(Trap(pygame.transform.flip(s,False,True),x,y+100))
        traps.append(Trap(s90,x-50,y+50))
        traps.append(Trap(pygame.transform.flip(s90,True,False),x+50,y+50))
        traps.append(Trap(block,x,y+50))
        return traps

        
        
        
      

    