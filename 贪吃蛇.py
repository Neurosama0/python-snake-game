import pygame
import copy
import random

snake_list=[[10,10]]
move_up=False
move_down=False
move_left=False
move_right=True
food_point=[random.randint(0,49)*10,random.randint(0,49)*10]
while food_point in snake_list:
    food_point=[random.randint(0,49)*10,random.randint(0,49)*10]
pygame.init()
clock=pygame.time.Clock()
font=pygame.font.SysFont('microsoftyahei',24)
big_font=pygame.font.SysFont('microsoftyahei',56)
screen=pygame.display.set_mode((500,500))
pygame.display.set_caption('贪吃蛇')
running=True
while running:
    clock.tick(20)
    screen.fill([255,255,255])
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_w and not move_down:
                move_up = True
                move_down = False
                move_left = False
                move_right = False
            if event.key==pygame.K_s and not move_up:
                move_up = False
                move_down = True
                move_left = False
                move_right = False
            if event.key==pygame.K_a and not move_right:
                move_up = False
                move_down = False
                move_left = True
                move_right = False
            if event.key==pygame.K_d and not move_left:
                move_up = False
                move_down = False
                move_left = False
                move_right = True
    pygame.draw.circle(screen,[255,0,0],food_point,5,0)
    for snake_point in snake_list:
        pygame.draw.circle(screen,[0,0,0,],snake_point,5,0)
    head = snake_list[0]
    if head[0]==food_point[0] and head[1]==food_point[1]:
        snake_list.append(food_point.copy())
        while food_point in snake_list and len(snake_list)<2500:
            food_point=[random.randint(0,49)*10,random.randint(0,49)*10]

    pos=len(snake_list)-1
    while pos>0:
        snake_list[pos]=copy.deepcopy(snake_list[pos-1])
        pos=pos-1

    if move_down:
        snake_list[pos][1]+=10
        if snake_list[pos][1]>=500:
            snake_list[pos][1]=0
    if move_up:
        snake_list[pos][1]-=10
        if snake_list[pos][1]<0:
            snake_list[pos][1]=490
    if move_left:
        snake_list[pos][0]-=10
        if snake_list[pos][0]<0:
            snake_list[pos][0]=490
    if move_right:
        snake_list[pos][0]+=10
        if snake_list[pos][0]>=500:
            snake_list[pos][0]=0

    if snake_list[0] in snake_list[1:]:
        running=False

    screen.blit(font.render('长度 %d' % len(snake_list),True,[0,0,0]),(10,10))
    pygame.display.update()

print('game over')
text=big_font.render('游戏结束',True,[255,0,0])
screen.blit(text,(250-text.get_width()//2,200))
text=font.render('长度 %d' % len(snake_list),True,[0,0,0])
screen.blit(text,(250-text.get_width()//2,270))
pygame.display.update()
end_time=pygame.time.get_ticks()+2000
while pygame.time.get_ticks()<end_time:
    pygame.event.pump()
    pygame.time.wait(50)
pygame.quit()
