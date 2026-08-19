# -*- coding: utf-8 -*-
"""
Created on Thu Jul 24 15:23:33 2025

@author: Chris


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


class Game:
    def __init__(self, WIDTH, HEIGHT, THRESH):
        self.WIDTH = WIDTH
        self.HEIGHT = HEIGHT
        self.THRESH = THRESH
        self.board = np.zeros((WIDTH,HEIGHT))
        self.GenerateBoard()
    
    def GenerateBoard(self):
        for i in range(self.WIDTH):
            for j in range(self.HEIGHT):
                while np.random.rand() > self.THRESH:
                    self.board[i][j] = 1
                    
    def NeighborCount(self):
        # live_nbors_count = self.board * 0
        frame = self.board
        for i in range(self.WIDTH):
            for j in range(self.HEIGHT):
                alive_count = 0
                
                #count dead/alive neighbors
                for k in range(-1,2):
                    if i + k == -1 or i + k == self.WIDTH:
                        continue
                    for l in range (-1,2):
                        if j + l == -1 or j + l == self.HEIGHT:
                            continue
                        if l == 0 and k == 0:
                            continue
                        if self.board[i+k][j+l] == 1:
                            alive_count += 1
                # live_nbors_count[i][j] = alive_count
                
            #cells with 2 or 3 neighbors continues in the next gen (frame)
            if self.board[i][j] == 1 and (alive_count == 2 or alive_count == 3):
                #print("continued at: {}, {}".format(i,j))
                frame[i][j] = self.board[i][j]
                continue
            
            #live cells w/ 3 or more neighbors dies
            elif self.board[i][j] == 1 and (alive_count >=4 or alive_count <2):
                #print("dying at:     {}, {}".format(i,j))
                frame[i][j] = 0
                
            #dead cells with exactly 3 live neighbors becomes live
            elif self.board[i][j] == 0 and alive_count == 3:
                #print("birthed at:   {}, {}".format(i,j))
                frame[i][j] = 1
        
        self.board = frame
        return 
    
    

    
game = Game(20,20,0.85)


# points = []

# ones_count = 0
# for i in range(size):
#     for j in range(size):
#         if board[i][j] == 1:
#             ones_count += 1
#             points.append((i,j))

# x = np.zeros(ones_count)
# y = np.zeros(ones_count)

# for i in range(ones_count):
#     x[i] = points[i][0]
#     y[i] = points[i][1]
    
# fig = figure()
# plt.scatter(x,y, marker='s')
# plt.xlim(0, size)
# plt.ylim(0, size)
# plt.show()
# plt.close()
