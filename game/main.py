import sys, random, pygame
from enemy import Enemy
from player import Player
from trap import Trap
from level_ups import Level_ups


pygame.init()
screen = pygame.display.set_mode((1024, 720))
clock = pygame.time.Clock()

start_time = pygame.time.get_ticks() #milliseconds
countdown=15 #seconds
coin_counter=0

# Load images
player_img = pygame.image.load('game/assets/images/player.png').convert_alpha()
cube_img = pygame.image.load('game/assets/images/cube.png').convert_alpha()
background = pygame.image.load('game/assets/images/background.png').convert_alpha()
game_over = pygame.image.load('game/assets/images/game_over.png').convert_alpha()
you_won = pygame.image.load('game/assets/images/you_won.png').convert_alpha()

spike = pygame.image.load('game/assets/images/spike.png').convert_alpha()
spike_90=pygame.image.load('game/assets/images/spike_90degrees.png').convert_alpha()
block=pygame.image.load('game/assets/images/block.png').convert_alpha()
coin=pygame.image.load('game/assets/images/coin.png').convert_alpha()


font = pygame.font.Font('game/assets/fonts/KiwiSoda.ttf',80)


# Player
p = Player(player_img, 50, 8)

traps=[]
trap=Trap.create_trap(spike,spike_90,block,200,500)
traps.extend(trap)
trap=Trap.create_trap(spike,spike_90,block,800,500)
traps.extend(trap)
trap=Trap.create_trap(spike,spike_90,block,200,100)
traps.extend(trap)
trap=Trap.create_trap(spike,spike_90,block,800,100)
traps.extend(trap)


coins=[]
x=250
y=250
#  for i in range(16):
#     coins.append(Level_ups(coin,x,y))
#     x+=50
#     y+=50
coins.append(Level_ups(coin,x,y))
coins.append(Level_ups(coin,x+50,y))
coins.append(Level_ups(coin,x+100,y))
coins.append(Level_ups(coin,x+150,y))
coins.append(Level_ups(coin,x+200,y))
coins.append(Level_ups(coin,x,y+50))
coins.append(Level_ups(coin,x,y+100))
coins.append(Level_ups(coin,x,y+150))
coins.append(Level_ups(coin,x,y+200))
coins.append(Level_ups(coin,x+200,y+50))
coins.append(Level_ups(coin,x+200,y+100))
coins.append(Level_ups(coin,x+200,y+150))
coins.append(Level_ups(coin,x+200,y+200))
coins.append(Level_ups(coin,x+50,y+200))
coins.append(Level_ups(coin,x+100,y+200))
coins.append(Level_ups(coin,x+150,y+200))
coins.append(Level_ups(coin,x+200,y+200))



        







# Enemies
enemy = []
for x in range(0):
    n = random.randint(3, 5)
    e = Enemy(cube_img, x*40, n)
    enemy.append(e)

running = True
flag=15
while running:

    screen.blit(background, (0, 0))
    

    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    elapsed_time = (pygame.time.get_ticks()-start_time)/1000
    remaining_time =int(max(0,countdown-elapsed_time))
    
    text=font.render(f"Time:{remaining_time}",True,(255,255,255))
    screen.blit(text,(700,20))
    text=font.render(f"Coins:{coin_counter}",True,(255,255,255))
    screen.blit(text,(10,20))

   
    if remaining_time==len(coins) and flag==remaining_time:
        screen.blit(coins[remaining_time-1].image,coins[remaining_time-1].pos)
    elif remaining_time==len(coins) and flag !=remaining_time:
        flag-=1
        coins.remove(coins[remaining_time])
        
       

    # Player movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]:
        p.move(up=True)
    if keys[pygame.K_s]:
        p.move(down=True)
    if keys[pygame.K_a]:
        p.move(left=True)
    if keys[pygame.K_d]:
        p.move(right=True)

    # Draw player
    screen.blit(p.image,p.pos)

    # Enemy movement & draw
    for e in enemy:
        e.move()
        screen.blit(e.image, e.pos)

    for t in traps:
        screen.blit(t.image,t.pos)

    # Collision check
    for e in enemy:
        if p.pos.colliderect(e.pos):
            screen.blit(game_over,(0,0))
            running = False

    for t in traps:
        if p.mask.overlap(t.spike_mask,(t.pos.right-p.pos.right,t.pos.top-p.pos.top)):
            screen.blit(game_over,(0,0))
            running = False
        for e in enemy:
            if e.mask_enemy.overlap(t.spike_mask,(t.pos.right-e.pos.right,t.pos.top-e.pos.top)):
                e.speed_table[0]=-e.speed_table[0]
                e.speed_table[1]=-e.speed_table[1]

    for coin in coins:
        if coin.coin_mask.overlap(p.mask,(p.pos.right-coin.pos.right,p.pos.top-coin.pos.top)):
            coins.remove(coin)
            coin_counter+=1
        

    if remaining_time<=0:
        screen.blit(you_won,(400,200))
        running=False
    pygame.display.update()
    clock.tick(60)
pygame.time.wait(2000)


