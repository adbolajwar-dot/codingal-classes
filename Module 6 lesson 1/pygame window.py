# Import Necessary Libraries
import pygame

# Initizliaze required modules
pygame.init()

# Setup window geometry
screen = pygame.display.set_mode((400,500))

# Create a loop to run till the game is quit by the user
done = False

while not done:

    # Create the event queue
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            done = True
    # Make the changes visible
    pygame.display.flip()

     