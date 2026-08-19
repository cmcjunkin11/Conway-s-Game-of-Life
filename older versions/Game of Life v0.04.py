# -*- coding: utf-8 -*-
"""

Game of Life Rules:
    any cell w/ fewer than 2 neighbors dies
    cells with 2 or 3 neighbors continues in the next gen (frame)
    cells w/ 3 or more neighbors dies
    dead cells with exactly 3 live neighbors becomes live

"""

from numpy import linspace,array,zeros
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.pyplot import plot,xlabel,ylabel,legend,show,figure, subplot
import matplotlib.animation as animation
from matplotlib.animation import FuncAnimation
from scipy.ndimage import convolve
import pygame

def initialize(size: int, thresh: float = 0.1) -> np.ndarray: 
    return (np.random.rand(size,size) < thresh).astype(int) 

    """
    select random cells and make them either live or dead
    1, True  = live
    0, False = dead
    """

def count_neighbors(b: np.ndarray) -> np.ndarray:
    """
    Count live neighbors for each cell.
    need to check
    [i-1][j-1] [i-1][j  ] [i-1][j+1]
    [i  ][j-1] [i  ][j  ] [i  ][j+1]
    [i+1][j-1] [i+1][j  ] [i+1][j+1]

    """
    kernel = np.array([[1, 1, 1],
                       [1, 0, 1],
                       [1, 1, 1]])
    
    return convolve(b, kernel, mode='wrap')

    
def update_board(board: np.ndarray) -> np.ndarray:
    """Update board state using Game of Life rules."""
    neighbors = count_neighbors(board)
    # Rule 1: Survivors (live cells with 2 or 3 neighbors)
    survivors = ((board == 1) & ((neighbors == 2) | (neighbors == 3))).astype(int) 
    # Rule 2: Births (dead cells with exactly 3 neighbors)
    births = ((board == 0) & (neighbors == 3)).astype(int) 
    return survivors | births
    

def simulate(size=500, thresh=0.1, epochs=500):
    
    game = initialize(size, thresh)
    
    # fig, ax = plt.subplots(figsize=(8, 8))
    # fig.set_dpi(150)
    
    # # Initial plot
    # im = ax.imshow(game, cmap='Greys', vmin=0, vmax=1)
    # ax.set_xticks([])
    # ax.set_yticks([])
    # ax.set_title("Conway's Game of Life | epochs = {}".format(epochs))
    
    pygame.init()
    window = pygame.display.set_mode((800, 600), pygame.RESIZABLE)
    clock = pygame.time.Clock()
    running = True
    
    
    colors = np.array([
        [0, 0, 0],
        [0, 200, 255],
        [255, 80, 80],
    ], dtype=np.uint8)
    
    
    while running:
        # poll for events
        # pygame.QUIT event means the user clicked X to close your window
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.VIDEORESIZE:
                window = pygame.display.set_mode(event.size, pygame.RESIZABLE)

        # fill the screen with a color to wipe away anything from last frame
        window.fill("purple")
    
        # RENDER YOUR GAME HERE
        game = update_board(game)
        
        rgb = colors[game]
        surf = pygame.surfarray.make_surface(rgb)
        surf = pygame.transform.scale(surf, window.get_size())
    
        window.blit(surf, (0, 0))
        # flip() the display to put your work on screen
        pygame.display.flip()
        clock.tick(60)  # limits FPS to 60

    pygame.quit()
    
    # def update(frame):
    #     nonlocal game
    #     game = update_board(game)
    #     im.set_array(game)
    #     return im
    
    # ani = FuncAnimation(fig, update, frames=epochs)
    
    # plt.show()
    # ani.save('animation_drawing.gif', fps=60)
    
    
if __name__ == "__main__":
    simulate()
