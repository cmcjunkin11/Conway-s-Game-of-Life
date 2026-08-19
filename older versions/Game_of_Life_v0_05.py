# -*- coding: utf-8 -*-
"""

Game of Life Rules:
    any cell w/ fewer than 2 neighbors dies
    cells with 2 or 3 neighbors continues in the next gen (frame)
    cells w/ 3 or more neighbors dies
    dead cells with exactly 3 live neighbors becomes live

"""

import numpy as np
from scipy.ndimage import convolve
import pygame
import datetime

def initialize(size: int = 100, thresh: float = 0.1) -> np.ndarray: 
    return (np.random.rand(size,size) < thresh).astype(int) 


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
    
def save(s, t, arr):
    # s = grid size
    # t = population threshold
    # arr = population list
    ts = datetime.datetime.now()
    ts = int(ts.timestamp())
    np.savetxt('runs/size-{0}-threshhold-{1}-{2}-data.csv'.format(s, str(t).replace('.', ''), ts), np.array(arr), delimiter=",", fmt='%s')           

def simulate(size, thresh):
    game = initialize(size, thresh)
    population = []

    pygame.init()
    window = pygame.display.set_mode((400, 400), pygame.RESIZABLE)
    clock = pygame.time.Clock()
    running = True
    
    colors = np.array([
        [0, 0, 0],
        [210, 0, 250],
    ], dtype=np.uint8)
    

    #Game Loop
    while running:

        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                save(size, thresh, population)
                running = False
            if event.type == pygame.VIDEORESIZE:
                window = pygame.display.set_mode(event.size, pygame.RESIZABLE)

        
        population.append(np.sum(game))
       
        # Check for stabilization (skip if insufficient data)
        if len(population) > 1: #this needs to be in for some reason
            if len(set(population[-5:]))==1:
                save(size, thresh, population)
                running = False
    

        game = update_board(game)

        # Rendering
        rgb = colors[game]
        surf = pygame.surfarray.make_surface(rgb)
        surf = pygame.transform.scale(surf, window.get_size())
    
        window.blit(surf, (0, 0))
        pygame.display.flip()
        clock.tick(60)  # limits FPS to 60
        
    # Final save on exit
    save(size, thresh, population)
    pygame.quit() 
    
    
if __name__ == "__main__":
    simulate(500, 0.08)
