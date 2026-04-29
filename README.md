# Conway's Game of Life Simulation
A Conway's Game of Life implementation in Python designed for data collection and analysis. The simulation captures per-generation statistics across configurable initial conditions, outputting structured CSV data for downstream analysis.

---

## Table of Contents
- [Overview](#overview)
- [Dependencies](#dependencies)
- [Rules](#rules)
- [Project Structure](#project-structure)
- [Usage](#usage)
- [Function Reference](#function-reference)
- [Output Data](#output-data)
- [Configuration](#configuration)

---

## Overview
This project simulates Conway's Game of Life on a toroidal grid (edges wrap around) and collects rich per-generation statistics including population, births, deaths, net change, cluster count, and largest cluster size. It is designed to support exploratory data analysis and data quality workflows.

---

## Dependencies
```
numpy
scipy
pygame
pandas
```
Install with:
```bash
pip install numpy scipy pygame pandas
```

---

## Rules
| Condition | Outcome |
|---|---|
| Live cell with fewer than 2 live neighbors | Dies (underpopulation) |
| Live cell with 2 or 3 live neighbors | Survives to next generation |
| Live cell with more than 3 live neighbors | Dies (overpopulation) |
| Dead cell with exactly 3 live neighbors | Becomes alive (reproduction) |

---

## Project Structure
```
project/
│
├── Game_of_Life_v0_06.py   # Main simulation script
├── README.md               # This file
└── runs/                   # Auto-created on first run, stores output CSVs
```

---

## Usage

### Single run with rendering:
```python
simulate(size=100, thresh=0.10, render=True)
```

### Single run headless (data collection only):
```python
simulate(size=100, thresh=0.10, render=False, max_generations=5000)
```

### Interactive rendering controls:
| Action | Result |
|---|---|
| Close window | Saves data and exits |
| Resize window | Scales the grid display |

---

## Function Reference

### `initialize(size, thresh) -> np.ndarray`
Creates the initial game board.

| Parameter | Type  | Default | Description                                  |
| --------- | ----- | ------- | -------------------------------------------- |
| `size`    | int   | 100     | Width and height of the square grid          |
| `thresh`  | float | 0.1     | Probability that any given cell starts alive |

Returns a 2D numpy array of 0s and 1s.

---

### `count_neighbors(b) -> np.ndarray`
Counts live neighbors for every cell simultaneously using a convolution kernel. Edges wrap around (toroidal grid).

| Parameter | Type | Description |
|---|---|---|
| `b` | np.ndarray | Current board state |

Returns a 2D array of neighbor counts with the same shape as `b`.

---

### `update_board(board) -> np.ndarray`
Applies Game of Life rules to produce the next generation board state.

| Parameter | Type | Description |
|---|---|---|
| `board` | np.ndarray | Current board state |

Returns a new 2D array representing the next generation.

---

### `collect_stats(generation, current, next_board) -> dict`
Computes per-generation statistics by comparing the current and next board states.

| Parameter | Type | Description |
|---|---|---|
| `generation` | int | Current generation number |
| `current` | np.ndarray | Board state before update |
| `next_board` | np.ndarray | Board state after update |

Returns a dictionary with the following fields:

| Field | Description |
|---|---|
| `generation` | Current generation number |
| `population` | Number of live cells |
| `births` | Cells that were dead and became alive |
| `deaths` | Cells that were alive and became dead |
| `net_change` | births minus deaths |
| `num_clusters` | Number of disconnected live regions |
| `largest_cluster` | Size of the largest live region in cells |

---

### `save(size, thresh, data)`
Saves collected simulation data to a timestamped CSV in the `runs/` directory. Creates the directory if it does not exist.

| Parameter | Type | Description |
|---|---|---|
| `size` | int | Grid size used in the simulation |
| `thresh` | float | Initial density threshold used |
| `data` | list[dict] | List of per-generation stat dictionaries |

Output filename format:
```
runs/size-{size}-threshold-{thresh}-{timestamp}-data.csv
```

---

### `simulate(size, thresh, render, max_generations)`
Main simulation loop. Initializes the board, runs generations, collects stats, handles rendering if enabled, detects stabilization, and saves output.

| Parameter         | Type  | Default | Description                                        |
| ----------------- | ----- | ------- | -------------------------------------------------- |
| `size`            | int   | 500     | Grid width and height                              |
| `thresh`          | float | 0.3     | Initial cell density                               |
| `render`          | bool  | False   | Enable pygame visualization                        |
| `max_generations` | int   | 10000   | Max generations before forced exit (headless only) |

**Stabilization detection:** The simulation exits when `net_change == 0`, indicating no births or deaths occurred in the last generation. When `render=False`, `max_generations` acts as a safety exit if stabilization is never reached.

---

## Output Data
Each run produces one CSV with one row per generation:

| Column            | Type | Description                     |
| ----------------- | ---- | ------------------------------- |
| `generation`      | int  | Generation number (0-indexed)   |
| `population`      | int  | Live cell count                 |
| `births`          | int  | New live cells this generation  |
| `deaths`          | int  | Cells that died this generation |
| `net_change`      | int  | births - deaths                 |
| `num_clusters`    | int  | Disconnected live regions       |
| `largest_cluster` | int  | Size of largest live region     |

---

## Limitations
No pattern detection for different [spaceship](https://en.wikipedia.org/wiki/Conway%27s_Game_of_Life#Pattern_taxonomy) patterns. This can cause some stabilized simulations to be under represented due to the nature of how some spaceships interact with each other.
