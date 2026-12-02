import pygame

pygame.init()

screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()

rect = pygame.Rect(375, 100, 50, 50)

velocity_y = 0
gravity = 1200  # pixels par seconde²

running = True

while running:
    dt = clock.tick(60) / 1000

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Physique
    velocity_y += gravity * dt
    rect.y += velocity_y * dt

    screen.fill((30, 30, 30))
    pygame.draw.rect(screen, (255, 255, 255), rect)

    pygame.display.flip()

pygame.quit()