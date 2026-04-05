import pygame 

pygame.init()

program.display.set_mode((400,500))

done = False
while not done:
    for event in pygame.event.get():
        if event == pygame.QUIT:
            pygame.quit()
    pygame.display.flip()

    