import pygame
import random

pygame.init()
pygame.display.set_caption("OSU")

WIDTH, HEIGHT = 1000, 800

radius = 20
gap = 10
min_dist = (2 * radius + gap) ** 2

running = True

clock = pygame.time.Clock()

dots = []

screen = pygame.display.set_mode((WIDTH, HEIGHT))

def position_valid(x, y, ignore=None):
    ok = True
        
    for dot in dots:
        dx = dot[0] - x
        dy = dot[1] - y

        if dx * dx + dy * dy < min_dist: 
            return False
        
    return True

def generating_dots():
    while len(dots) < 6:
        x = random.randint(50, WIDTH-50)
        y = random.randint(50, HEIGHT-50)
        
        if position_valid(x, y): 
            dots.append([x, y])
            
generating_dots()

while running:
    clock.tick(60)
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
        if event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = pygame.mouse.get_pos()
            
            for dot in dots:
                dx = dot[0] - mx
                dy = dot[1] - my
                
                if (dx * dx) + (dy * dy) < radius * radius:
                    while True:
                        new_x = random.randint(50, WIDTH-50)
                        new_y = random.randint(50, HEIGHT-50)
                        
                        if position_valid(new_x, new_y, dot):
                            dot[0] = new_x
                            dot[1] = new_y
                            break                    
                
                    
    screen.fill((30, 30, 30))
    
    for dot in dots:
        pygame.draw.circle(screen, (255, 255, 255), dot, radius)
        
    pygame.display.flip()
    