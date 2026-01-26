import sys, random, pygame
from enemy import Enemy
from player import Player
from trap import Trap
from level_ups import Level_ups

def main():

    start_time = pygame.time.get_ticks() #milliseconds
    countdown=15 #seconds
    coin_counter=0
    game_outcome=0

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

    surf = font_rq.render('Quit',True, 'white')
    surf1= font_rq.render('Restart',True,'white')
    surf_c = font_rq.render(f"Collected Coins:{coin_counter}",True,'white')
    button = pygame.Rect(400,600,190,200)
    button1 = pygame.Rect(330,100,350,100)

    button_w = pygame.Rect(400,600,190,200)
    button1_w = pygame.Rect(330,100,350,100)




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
    x=275
    y=200
    spacing=100
    size=5
    #  for i in range(16):
    #     coins.append(Level_ups(coin,x,y))
    #     x+=50
    #     y+=50
    game_screen = True
    n=random.randint(1, 4)
    picked=[False,False,False,False]


    while  game_screen:
        if picked[0]==False and n==1:
            for i in range(1,size):
                coins.append(Level_ups(coin,x+i*spacing,y))
            picked[0]=True
        if picked[1]==False and n==2:
            for i in range(1,size):
                coins.append(Level_ups(coin,x+i*spacing,y+(size-1)*spacing))
            picked[1]=True
        if picked[2]==False and n==3:
            for i in range(1,size):
                coins.append(Level_ups(coin,x,y+i*spacing))
            picked[2]=True
        if picked[3]==False and n==4:
            for i in range(1,size):
                coins.append(Level_ups(coin,x+(size-1)*spacing,y+i*spacing))
            picked[3]=True
        n=random.randint(1, 4)
        if all(picked):
            game_screen = False
            




    # Enemies
    enemy = []
    for x in range(10):
        n = random.randint(3, 5)
        e = Enemy(cube_img, x*40, n)
        enemy.append(e)

    running = True

    while running:

        screen.blit(background, (0, 0))
        

        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()

        elapsed_time = (pygame.time.get_ticks()-start_time)/1000
        remaining_time =int(max(0,countdown-elapsed_time))
        
        text=font.render(f"Time:{remaining_time}",True,(255,255,255))
        screen.blit(text,(750,20))
        text=font.render(f"Coins:{coin_counter}",True,(255,255,255))
        screen.blit(text,(10,20))

    
            
        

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
                running =False
            for e in enemy:
                if e.mask_enemy.overlap(t.spike_mask,(t.pos.right-e.pos.right,t.pos.top-e.pos.top)):
                    e.speed_table[0]=-e.speed_table[0]
                    e.speed_table[1]=-e.speed_table[1]

        
        if coins:
            if running !=False:
                screen.blit(coins[0].image,coins[0].pos)
            if coins[0].coin_mask.overlap(p.mask,(p.pos.right-coins[0].pos.right,p.pos.top-coins[0].pos.top)):
                coins.remove(coins[0])
                coin_counter+=1
            

            

        if remaining_time<=0:
            screen.blit(you_won,(400,200))#delete
            game_outcome=1
            running=False
        pygame.display.update()
        clock.tick(60)


    surf_c = font_rq.render(f"Collected Coins:{coin_counter}",True,'white')
    end_screen = True
    if game_outcome==0:
    
        while end_screen:
            screen.blit(game_over, (0,0))

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    end_screen = False

                if event.type == pygame.MOUSEBUTTONDOWN:
                    if button.collidepoint(event.pos):
                        end_screen = False
                    if button1.collidepoint(event.pos):
                        main()

            a, b = pygame.mouse.get_pos()
            if button1.collidepoint((a, b)):
                pygame.draw.rect(screen, (255,0,0), button1)
            else:
                pygame.draw.rect(screen, (210,0,20), button1)
            
            if button.collidepoint((a, b)):
                pygame.draw.rect(screen, (255,0,0), button)
            else:
                pygame.draw.rect(screen, (210,0,20), button)

            screen.blit(surf_c,(160,button.y-100))
            screen.blit(surf, (button.x+5, button.y+5))
            screen.blit(surf1, (button1.x+5, button1.y+5))
            pygame.display.update()
            clock.tick(60)
    else:
        while end_screen:
            screen.blit(you_won, (0,0))
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    end_screen = False

                if event.type == pygame.MOUSEBUTTONDOWN:
                    if button_w.collidepoint(event.pos):
                        end_screen = False
                    if button1_w.collidepoint(event.pos):
                        main()

            a, b = pygame.mouse.get_pos()
            if button1_w.collidepoint((a, b)):
                pygame.draw.rect(screen, (0,255,0), button1_w)
            else:
                pygame.draw.rect(screen, (0,210,20), button1_w)
            
            if button_w.collidepoint((a, b)):
                pygame.draw.rect(screen, (0,255,0), button_w)
            else:
                pygame.draw.rect(screen, (0,210,20), button_w)

            screen.blit(surf_c,(160,button.y-100))
            screen.blit(surf, (button_w.x+5, button_w.y+5))
            screen.blit(surf1, (button1_w.x+5, button1_w.y+5))
            pygame.display.update()
            clock.tick(60)

    pygame.quit()
    sys.exit()


done =0 

if done == 0:
    pygame.init()
    screen = pygame.display.set_mode((1024, 720))
    clock = pygame.time.Clock()
    menu_screen=True
    font_rq = pygame.font.Font('game/assets/fonts/KiwiSoda.ttf',100)
    surf_mp= font_rq.render('Play',True,'white')
    button_mp= pygame.Rect(400,200,190,105)

    surf_mq = font_rq.render('Quit',True, 'white')
    button_mq = pygame.Rect(400,500,190,100)

    surf_game_name= font_rq.render('Cuber', True ,'white')
    black=(0,0,0)
    screen.fill(black)



    while menu_screen:
        screen.fill(black)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                if button_mq.collidepoint(event.pos):
                    pygame.quit()
                    sys.exit()
                if button_mp.collidepoint(event.pos):
                    main()
                    menu_screen=False

        a, b = pygame.mouse.get_pos()
        if button_mp.collidepoint((a, b)):
            pygame.draw.rect(screen, (0,255,0), button_mp)
        else:
            pygame.draw.rect(screen, (0,210,20), button_mp)
            
        if button_mq.collidepoint((a, b)):
            pygame.draw.rect(screen, (255,0,0), button_mq)
        else:
            pygame.draw.rect(screen, (210,0,20), button_mq)

        screen.blit(surf_mq, (button_mq.x+5, button_mq.y+5))
        screen.blit(surf_mp, (button_mp.x+5, button_mp.y+5))
        screen.blit(surf_game_name, (375,355))
        pygame.display.update()
        clock.tick(60)
        done +=1
main()

