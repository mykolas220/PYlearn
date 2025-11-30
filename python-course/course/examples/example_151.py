# Example for Level 151: Pygame Simple: Moving rectangle
import pygame
import sys

pygame.init()
size = width, height = 800, 600
speed = [0, 0]
rect_pos = [width // 2 - 25, height // 2 - 25]
rect_size = [50, 50]
color = (0, 128, 255)
screen = pygame.display.set_mode(size)
clock = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                speed[0] = -5
            elif event.key == pygame.K_RIGHT:
                speed[0] = 5
            elif event.key == pygame.K_UP:
                speed[1] = -5
            elif event.key == pygame.K_DOWN:
                speed[1] = 5
        elif event.type == pygame.KEYUP:
            if event.key in (pygame.K_LEFT, pygame.K_RIGHT):
                speed[0] = 0
            if event.key in (pygame.K_UP, pygame.K_DOWN):
                speed[1] = 0

    rect_pos[0] += speed[0]
    rect_pos[1] += speed[1]

    # Collisions - keep inside window
    collided = False
    if rect_pos[0] < 0:
        rect_pos[0] = 0
        collided = True
    if rect_pos[0] + rect_size[0] > width:
        rect_pos[0] = width - rect_size[0]
        collided = True
    if rect_pos[1] < 0:
        rect_pos[1] = 0
        collided = True
    if rect_pos[1] + rect_size[1] > height:
        rect_pos[1] = height - rect_size[1]
        collided = True

    if collided:
        color = (255, 50, 50)
    else:
        color = (0, 128, 255)

    screen.fill((255, 255, 255))
    pygame.draw.rect(screen, color, (*rect_pos, *rect_size))
    pygame.display.flip()
    clock.tick(60)
