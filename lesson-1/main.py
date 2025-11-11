import pygame

pygame.init()
window = pygame.display.set_mode([1000, 500])

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # To'rtburchak
    # pygame.draw.rect(window, "yellow", pygame.Rect(100, 150, 50, 50))

    # Aylana chizish
    pygame.draw.circle(window, "blue", [500, 200], 70)

    # To'g'ri chiziq chizish
    pygame.draw.line(window, "red",
                     (800, 0), (500, 500), 10)

    pygame.display.update()

pygame.quit()
