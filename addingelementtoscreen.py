
import pygame

pygame.init()

screen = pygame.display.set_mode((640, 480))
pygame.display.set_caption("My first game screen")

white = (255, 255, 255)
blue = (0, 0, 255)
black = (0, 0, 0)

font = pygame.font.Font(None, 36)
text = font.render("Hello Pygame!", True, black)

rect_x = 640 // 2 - 50
rect_y = 480 // 2 - 25
rect_width = 100
rect_height = 50

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(white)
    pygame.draw.rect(screen, blue, (rect_x, rect_y, rect_width, rect_height))
    screen.blit(text, (10, 10))

    pygame.display.flip()

pygame.quit()
