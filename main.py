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