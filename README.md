A simulation running John Conway's "Game of Life", a cellular automaton simulation running on a 2-dimensional grid. It uses some basic rules based upon it's neighbors in any of cardinal and inter-cardinal direcitons to determine if the cell should continue, populate, or die. 

The rules are as follows:
- A live cell with 2 or less live neighbors dies
- A live cell with 2 or 3 live neighbors remains
- A live cell with 3 or more neighbors dies
- A dead cell with 3 neighbors becomes a live cell

This simulation uses Matplotlib's animation package, and produces the result below in the same directory as the script.


![animation_drawing](https://github.com/user-attachments/assets/d006351f-a4e3-4ac7-890c-0f7bd4807b76)
