import pygame

pygame.init()

screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()

rect = pygame.Rect(375, 100, 50, 50)

ground = pygame.Rect(0, 550, 800, 50)
score = 0


velocity_y = 0
gravity = 1200  # pixels par seconde²

running = True

while running:
    dt = clock.tick(60) / 1000

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Physique
    if rect.colliderect(ground) == False:
        velocity_y += gravity * dt
        rect.y += velocity_y * dt

    if rect.colliderect(ground) == True:
        print("Collision !")
        rect = pygame.Rect(375, 550, 50, 50)

    screen.fill((30, 30, 30))
    pygame.draw.rect(screen, (255, 255, 255), rect)

    if rect.colliderect(ground):
        print("Collision !")

    pygame.display.flip()

pygame.quit()