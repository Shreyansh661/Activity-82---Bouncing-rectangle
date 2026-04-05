import pygame
import random

pygame.init()
x = 100
y = 100

speed = [1,-1]

colours = ["Blue","Green","Red","Orange","Yellow","Purple","Pink",]
colours2 = ["Green","Blue","Red","Purple","Yellow","Pink",]
win = pygame.display.set_mode((800,600))

move1 = random.randint(0,800)
move2 = random.randint(0,500)

c1 = random.choice(colours)
c2 = random.choice(colours2)

rect=pygame.draw.rect(win,c1,pygame.Rect(x,y,70,80))

clock = pygame.time.Clock()

run = True

while run:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    if rect.top <= 0 or rect.bottom >= 600:
        speed[1] = -speed[1]
        c1 = random.choice(colours)
        c2 = random.choice(colours2)
    if rect.left <= 0 or rect.right >= 800:
        speed[0] = -speed[0]
        c1 = random.choice(colours)
        c2 = random.choice(colours2)

    if c1 == c2:
        c2 = 0
    win.fill(c2)
    rect = rect.move(speed)
    rect = pygame.draw.rect(win,c1,pygame.Rect(rect.x,rect.y,70,80))
    

    clock.tick(120)
    pygame.display.flip()