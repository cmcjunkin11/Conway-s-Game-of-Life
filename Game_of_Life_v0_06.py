# -*- coding: utf-8 -*-
"""
Game of Life Rules:
    any cell w/ fewer than 2 neighbors dies
    cells with 2 or 3 neighbors continues in the next gen (frame)
    cells w/ more than 3 neighbors dies
    dead cells with exactly 3 live neighbors becomes live
"""

import os
import sys
import numpy as np
from scipy.ndimage import convolve, label, generate_binary_structure
import pygame
import datetime
import pandas as pd


def initialize(size: int = 500, thresh: float = 0.3) -> np.ndarray:
    if thresh > 1 or thresh < 0:
        sys.exit("Threshold out of bounds.")
    return (np.random.rand(size, size) < thresh).astype(int)


def count_neighbors(b: np.ndarray) -> np.ndarray:
    """Count live neighbors for each cell using convolution."""
    kernel = np.array([[1, 1, 1],
                       [1, 0, 1],
                       [1, 1, 1]])
    return convolve(b, kernel, mode='wrap')


def update_board(board: np.ndarray) -> np.ndarray:
    """Update board state using Game of Life rules."""
    neighbors = count_neighbors(board)
    survivors = ((board == 1) & ((neighbors == 2) | (neighbors == 3))).astype(int)
    births = ((board == 0) & (neighbors == 3)).astype(int)
    return survivors | births


def collect_stats(generation: int, current: np.ndarray, next_board: np.ndarray) -> dict:
    """
    Collect per-generation statistics by comparing current and next board state.
    
    Returns a dict with:
        - generation:      current generation number
        - population:      number of live cells
        - births:          cells that were dead and are now alive
        - deaths:          cells that were alive and are now dead
        - net_change:      births minus deaths
        - num_clusters:    number of disconnected live regions
        - largest_cluster: size of the largest live region
    """
    population = int(np.sum(current))
    births = int(np.sum((current == 0) & (next_board == 1)))
    deaths = int(np.sum((current == 1) & (next_board == 0)))

    s = generate_binary_structure(2,2)
    
    labeled, num_clusters = label(current, s)
    if num_clusters > 0:
        cluster_sizes = np.bincount(labeled.ravel())[1:]  # exclude background (0)
        largest_cluster = int(cluster_sizes.max())
    else:
        largest_cluster = 0

    return {
        'generation':      generation,
        'population':      population,
        'births':          births,
        'deaths':          deaths,
        'net_change':      births - deaths,
        'num_clusters':    num_clusters,
        'largest_cluster': largest_cluster,
    }


def save(size: int, thresh: float, data: list[dict]):
    """Save simulation data to a CSV in the runs/ directory."""
    os.makedirs('runs', exist_ok=True)
    ts = int(datetime.datetime.now().timestamp())
    filename = 'runs/size-{0}-threshold-{1}-{2}-data.csv'.format(
        size, str((np.round(thresh / 0.05) * 0.05).round(2)).replace('.', ''), ts
    )
    pd.DataFrame(data).to_csv(filename, index=False)
    print(f"Saved: {filename}")


def simulate(size: int, thresh: float, render: bool = False, max_generations: int = 10000):
    game = initialize(size, thresh)
    data = []
    generation = 0
    saved = False  # guard against double-saving
    
    
    if render:
        pygame.init()
        window = pygame.display.set_mode((400, 400), pygame.RESIZABLE)
        clock = pygame.time.Clock()
        """colors[[background R,G,B],
                  [cellular   R,G,B]]"""
        colors = np.array([
            [0,   0,   0  ],
            [210, 0,   250],
        ], dtype=np.uint8)

    
    running = True
    while running:

        # Event handling
        if render:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                if event.type == pygame.VIDEORESIZE:
                    window = pygame.display.set_mode(event.size, pygame.RESIZABLE)

        next_game = update_board(game)

        # Collect stats for this generation
        stats = collect_stats(generation, game, next_game)
        data.append(stats)

        # Check for stabilization: last 5 populations all identical
        if len(data) >= 5:
            recent_pops = [d['net_change'] for d in data[-5:]]
            if len(set(recent_pops)) == 1:
                if not saved:
                    save(size, thresh, data)
                    saved = True
                running = False

        game = next_game
        generation += 1
        
        if not render and generation >= max_generations:
            # if not saved:
                # save(size, thresh, data)
                # saved = True
            running = False

        # Rendering
        if render:
            rgb = colors[game]
            surf = pygame.surfarray.make_surface(rgb)
            surf = pygame.transform.scale(surf, window.get_size())
            window.blit(surf, (0, 0))
            pygame.display.flip()
            clock.tick(60)

    # Save on window close if not already saved
    if not saved:
        save(size, thresh, data)
    
    if render:
        pygame.quit()


if __name__ == "__main__":
    # for s in np.arange(200, 1000, 9).astype(int):
    # for i in np.arange(1,7):
    for t in np.linspace(0.05, 0.95, 19):
        simulate(100, t, render = False, max_generations = 5000)
            
            
        
        