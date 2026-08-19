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

def main():
    size = 300
    thresh = 0.925
    board = np.zeros((size,size))
    
    """
    select random cells and make them either live or dead
    1 = live
    0 = dead
    """
    
    for i in range(size):
        for j in range(size):
            while np.random.rand() > thresh:
                board[i][j] = 1
            
    """
    now need to implement a feature to scan through each cell and determine the status of its neighbors
    
    need to check
    [i-1][j-1] [i-1][j  ] [i-1][j+1]
    [i  ][j-1] [i  ][j  ] [i  ][j+1]
    [i+1][j-1] [i+1][j  ] [i+1][j+1]
    """
        
    # for f in range(100):
        
    fig, ax = plt.subplots()
    fig.set_dpi(200)
    ax.set_xlim(0, size)
    ax.set_ylim(0, size)
    ax.set_aspect('equal')
    
    
        
    def animate(f):
        global board
    
        live_nbors_count = board * 0
    
        frame = board * 0
        
        for i in range(size):
            for j in range(size):
                alive_count = 0
                
                #count dead/alive neighbors
                for k in range(-1,2):
                    if i + k == -1 or i + k == size:
                        continue
                    for l in range (-1,2):
                        if j + l == -1 or j + l == size:
                            continue
                        if l == 0 and k == 0:
                            continue
                        if board[i+k][j+l] == 1:
                            alive_count += 1
                            
                live_nbors_count[i][j] = alive_count
                
                """
                draw new frame with rules
                """
                
                #cells with 2 or 3 neighbors continues in the next gen (frame)
                if board[i][j] == 1 and (alive_count == 2 or alive_count == 3):
                    #print("continued at: {}, {}".format(i,j))
                    frame[i][j] = board[i][j]
                    continue
                
                #live cells w/ 3 or more neighbors dies
                elif board[i][j] == 1 and (alive_count >=4 or alive_count <2):
                    #print("dying at:     {}, {}".format(i,j))
                    frame[i][j] = 0
                    
                #dead cells with exactly 3 live neighbors becomes live
                elif board[i][j] == 0 and alive_count == 3:
                    #print("birthed at:   {}, {}".format(i,j))
                    frame[i][j] = 1
        
        board = frame
        
        points = []
        
        ones_count = 0
        for i in range(size):
            for j in range(size):
                if board[i][j] == 1:
                    ones_count += 1
                    points.append((i,j))
        
        x = np.zeros(ones_count)
        y = np.zeros(ones_count)
        
        for i in range(ones_count):
            x[i] = points[i][0]
            y[i] = points[i][1]
        
        ax.clear()  # Clear previous plot
        ax.set_xlim(0, size)
        ax.set_ylim(0, size)
        ax.axes.get_xaxis().set_visible(False)
        ax.axes.get_yaxis().set_visible(False)
        ax.set_aspect('equal')
        ax.scatter(x, y, color='black', marker='s', s=3)  # Plot the live cells
    
    # Create an animation
    ani = FuncAnimation(fig, animate, frames=200, interval=200)
    ani.save('animation_drawing.gif', fps=60)


# fig = figure(dpi=600)
# plt.scatter(x,y, marker='s', s=5)
# plt.xlim(0, size)
# plt.ylim(0, size)
# plt.xticks([])  # Remove x-axis ticks
# plt.yticks([])  # Remove y-axis ticks
# plt.show()
# plt.close()

    
if __name__ == "__main__":
    main()
