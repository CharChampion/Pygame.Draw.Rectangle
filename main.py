# Write a program to create a Pygame window with a rectangle in it.
# Keep the background colour as - black RGB(0,0,0) and color of the rectangle as blue (0, 125, 255).
# Position the rectangle anywhere on the screen.
# Try changing the values of top, left, height and width to see how the position and size of the rectangle changes.

import pygame
pygame.init()
screen = pygame.display.set_mode((600,400))
pygame.draw.rect(screen,(255,0,0), pygame.Rect(130,130,200,400),1)
pygame.draw.rect(screen,(0,125,255), pygame.Rect(300,300,100,200),0)
while True:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
    
    pygame.display.flip()

