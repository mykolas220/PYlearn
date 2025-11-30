# Simple Pong clone with Pygame
import pygame
import sys

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

paddle_width, paddle_height = 10, 100
ball_size = 12

left_paddle = pygame.Rect(10, HEIGHT//2 - paddle_height // 2, paddle_width, paddle_height)
right_paddle = pygame.Rect(WIDTH - 20, HEIGHT//2 - paddle_height // 2, paddle_width, paddle_height)
ball = pygame.Rect(WIDTH // 2, HEIGHT // 2, ball_size, ball_size)

ball_speed = [4, 3]
left_speed, right_speed = 0,0

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit(); sys.exit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_w:
                left_speed = -5
            elif event.key == pygame.K_s:
                left_speed = 5
            elif event.key == pygame.K_UP:
                right_speed = -5
            elif event.key == pygame.K_DOWN:
                right_speed = 5
        elif event.type == pygame.KEYUP:
            if event.key in (pygame.K_w, pygame.K_s):
                left_speed = 0
            if event.key in (pygame.K_UP, pygame.K_DOWN):
                right_speed = 0

    left_paddle.y += left_speed
    right_paddle.y += right_speed
    # clamp
    left_paddle.y = max(0, min(HEIGHT - paddle_height, left_paddle.y))
    right_paddle.y = max(0, min(HEIGHT - paddle_height, right_paddle.y))

    ball.x += ball_speed[0]
    ball.y += ball_speed[1]

    if ball.top <= 0 or ball.bottom >= HEIGHT:
        ball_speed[1] = -ball_speed[1]

    if ball.colliderect(left_paddle) or ball.colliderect(right_paddle):
        ball_speed[0] = -ball_speed[0]

    if ball.left <= 0 or ball.right >= WIDTH:
        # reset
        ball.center = (WIDTH // 2, HEIGHT // 2)
        ball_speed = [4, 3]

    screen.fill((0, 0, 0))
    pygame.draw.rect(screen, (255, 255, 255), left_paddle)
    pygame.draw.rect(screen, (255, 255, 255), right_paddle)
    pygame.draw.ellipse(screen, (255,255,255), ball)
    pygame.display.flip()
    clock.tick(60)
