import pygame
import random

pygame.init()

WIDTH, HEIGHT = 800, 800

running = True

clock = pygame.time.Clock()

dots = [[random.randint(50, WIDTH-50), random.randint(50, HEIGHT-50)] for j in range(6)]

screen = pygame.display.set_mode((WIDTH, HEIGHT))

while running:
    clock.tick(60)
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
        if event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = pygame.mouse.get_pos()
            
            for dot in dots:
                if (dot[0] - mx) ** 2 + (dot[1] - my) ** 2 <= 20 ** 2:
                    dot[0] = random.randint(50, WIDTH-50)
                    dot[1] = random.randint(50, HEIGHT-50)
                    
    screen.fill((0, 0, 0))
    
    for dot in dots:
        pygame.draw.circle(screen, (255, 255, 255), dot, 20)
        
    pygame.display.flip()