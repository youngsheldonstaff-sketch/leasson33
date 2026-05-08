import pygame

pygame.init()

screen = pygame.display.set_mode((640, 480))
pygame.display.set_caption("Sprite Movement")

white = (255, 255, 255)
red = (255, 0, 0)
blue = (0, 0, 255)

player = pygame.Rect(50, 50, 40, 40)
enemy = pygame.Rect(300, 300, 40, 40)

clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP]:
        player.y -= 5
    if keys[pygame.K_DOWN]:
        player.y += 5
    if keys[pygame.K_LEFT]:
        player.x -= 5
    if keys[pygame.K_RIGHT]:
        player.x += 5

    screen.fill(white)
    pygame.draw.rect(screen, red, player)
    pygame.draw.rect(screen, blue, enemy)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()