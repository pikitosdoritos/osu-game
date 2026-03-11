import pygame
import random

pygame.init()

WIDTH, HEIGHT = 800, 800

running = True

dots = [[random.randint(50, WIDTH-50), random.randint(50, HEIGHT-50)] for j in range(6)]

screen = pygame.display.set_mode((WIDTH, HEIGHT))
