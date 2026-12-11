import pygame

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch the Ball")
clock = pygame.time.Clock()

running = True
while running:
    # EVENTS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # DRAW
    screen.fill((20, 20, 35))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
import pygame
import random

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch the Ball")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)

# Basket setup
basket_w, basket_h = 100, 20
basket_x = WIDTH // 2 - basket_w // 2
basket_y = HEIGHT - 50
basket_speed = 8

# Ball setup
ball_radius = 15
ball_x = random.randint(ball_radius, WIDTH - ball_radius)
ball_y = 0
ball_speed = 5

score = 0
running = True

while running:
    # 1. EVENTS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # 2. MOVEMENT & LOGIC
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and basket_x > 0:
        basket_x -= basket_speed
    if keys[pygame.K_RIGHT] and basket_x < WIDTH - basket_w:
        basket_x += basket_speed

    ball_y += ball_speed

    basket_rect = pygame.Rect(basket_x, basket_y, basket_w, basket_h)
    ball_rect = pygame.Rect(ball_x - ball_radius, ball_y - ball_radius, ball_radius * 2, ball_radius * 2)

    if basket_rect.colliderect(ball_rect):
        score += 1
        ball_y = 0
        ball_x = random.randint(ball_radius, WIDTH - ball_radius)
    elif ball_y > HEIGHT:
        ball_y = 0
        ball_x = random.randint(ball_radius, WIDTH - ball_radius)

    # 3. DRAW
    screen.fill((20, 20, 35))
    pygame.draw.rect(screen, (0, 200, 150), basket_rect)
    pygame.draw.circle(screen, (255, 100, 100), (ball_x, ball_y), ball_radius)

    score_text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(score_text, (10, 10))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()