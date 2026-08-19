
Intro

This originally started out as a fun way to learn real-time simulation techniques and visualization, with a moderate interest in the dynamics and evolution of a simulation as the population changes over time.

Conway's Game of Life is a well documented 2D cellular-automata game, where just by a few simple rules, cells populate and depopulate based off of their number of neighbors, alive or dead. Most implementations of this game feature user input, and an infinite space with time controls. My version isn't that. My version contains the game to a toroidal n x n boundary, and just lets the dice roll.

Here I will discuss the development of this project, as well as some problems, and light data-analysis. All data used in this analysis comes from data generated in a 100 x 100 grid.


Methods

Rather than having the cells run into a boundary with no where to go (and quickly dying off), and to emulate an infinite space, I wrapped the boundary around so that the cells have a better chance at populating or dying.

Since the idea is to determine which combinations of an initial population (determined by a threshold) and grid space would allow for a simulation to continue for seemingly forever. I don't have the time to let these run forever on my local desktop (and would much rather use it for other things), so an arbitrary limit of 5000 generations was implemented. The generation limitation was empirically determined by testing earlier iterations of the simulation, and a little bit of "this feels like a good enough number to get the results I'm looking for."

Originally, the simulation loop incorporated a double loop to scan through each cell and its 8 neighbors individually. As generations and the game boundary size grew, simulations took longer and longer. After doing some light research and consulting our AI overlords, I settled on SciPy's compiled C convolution algorithm over Python's interpreter overhead. In the first iterations of the program, "Game_of_Life_v0.01.py", time to run over 5000 generations for one run (threshold value is irrelevant since there was no early cutoff implementation) took 346.765625 seconds. Disabling the early stabilization in version 6 brings each simulation to run for just under 2 seconds!

| Threshold | Seconds to Run |
| --------- | -------------- |
| 0.05      | 1.765625       |
| 0.1       | 1.765625       |
| 0.15      | 1.90625        |
| 0.2       | 1.765625       |
| 0.25      | 1.796875       |
| 0.3       | 1.71875        |
| 0.35      | 1.6875         |
| 0.4       | 1.703125       |
| 0.45      | 1.703125       |
| 0.5       | 1.71875        |
| 0.55      | 1.6875         |
| 0.6       | 1.6875         |
| 0.65      | 1.734375       |
| 0.7       | 1.6875         |
| 0.75      | 1.765625       |
| 0.8       | 1.75           |
| 0.85      | 1.984375       |
| 0.9       | 1.59375        |
| 0.95      | 1.515625       |

Intended data analysis guided which data should be extracted. Since I was interested in the evolution of a simulation over time, I needed to save each generation after the changes to the game state. In earlier versions, there was a save bug where it would double save once the 5000 generation limit was hit. Overall it didn't appear to be detrimental, but it was still a bug that had a potential to yield undesired behavior, so a simple save flag was implemented. Live and dead cells were collected, as well as deaths and births. Though one could infer information from just the live or dead count, I thought I would save some time on the data analytics side and include it just in case it happened to be useful. Cluster count and largest cluster were included as another possibly meaningful method to measure the stability of a simulation. The reasoning being if the simulation is stable, I would expect see cluster count increase and largest cluster decrease.

Fixed seeds weren't used. I figured an individual run was somewhat meaningless by itself, but if another curious individual could collect multiple runs of the same parameters with unseeded random states, they should statistically find themselves upon similar findings.



Data Analysis

Here are some lovely graphs and data:

![[./Graphs/median_max_generation.png|500]]


|           |        |        |         |         |         |
| --------- | ------ | ------ | ------- | ------- | ------- |
| Threshold | Mean   | Median | Q25     | Q75     | IQR     |
| 0.05      | 390.2  | 20     | 12      | 664     | 652     |
| 0.1       | 1296.5 | 1010.5 | 951     | 1624    | 673     |
| 0.15      | 2500   | 1996   | 1259.25 | 3236.25 | 1977    |
| 0.2       | 2446.4 | 2530   | 1377.5  | 3137    | 1759.5  |
| 0.25      | 1718.3 | 1582   | 938     | 2233.25 | 1295.25 |
| 0.3       | 1700.4 | 1608   | 1112.25 | 2231.5  | 1119.25 |
| 0.35      | 2029.8 | 2008.5 | 1399.5  | 2730    | 1330.5  |
| 0.4       | 2296.6 | 1770   | 1186    | 2711    | 1525    |
| 0.45      | 2392.7 | 1580.5 | 1171    | 3786.5  | 2615.5  |
| 0.5       | 2079   | 1736.5 | 1228    | 2275.5  | 1047.5  |
| 0.55      | 2242.1 | 1974.5 | 1573.5  | 2593.5  | 1020    |
| 0.6       | 2266.1 | 2203   | 1629    | 2900.25 | 1271.25 |
| 0.65      | 1893.5 | 1847   | 1621.5  | 2381    | 759.5   |
| 0.7       | 2106.2 | 1414.5 | 900.75  | 2642.25 | 1741.5  |
| 0.75      | 841.7  | 201.5  | 27.25   | 440.25  | 413     |
| 0.8       | 334.6  | 15     | 10.75   | 29      | 18.25   |
| 0.85      | 120    | 6      | 6       | 7       | 1       |
| 0.9       | 6.1    | 6      | 6       | 6       | 0       |
| 0.95      | 5.3    | 5      | 5       | 5.75    | 0.75    |


![[./Graphs/stabilization_rate.png|500]]

Stability is defined here as any simulation that ends in something akin to a freeze; there are no births or deaths, and the entire population is maintained above zero. The graph above shows the ratio of simulations that have stabilized into this frozen state. One way of interpreting this graph is a perfect measure of 1 means 100% of the simulations stabilized before the 5000 generation limit.

| threshold | died | still_fluctuating | stabilized |
| --------- | ---- | ----------------- | ---------- |
| 0.05      | 0    | 0                 | 1          |
| 0.1       | 0    | 0                 | 1          |
| 0.15      | 0    | 0.2               | 0.8        |
| 0.2       | 0    | 0                 | 1          |
| 0.25      | 0    | 0                 | 1          |
| 0.3       | 0    | 0                 | 1          |
| 0.35      | 0    | 0                 | 1          |
| 0.4       | 0    | 0.2               | 0.8        |
| 0.45      | 0    | 0.2               | 0.8        |
| 0.5       | 0    | 0.1               | 0.9        |
| 0.55      | 0    | 0.1               | 0.9        |
| 0.6       | 0    | 0                 | 1          |
| 0.65      | 0    | 0                 | 1          |
| 0.7       | 0    | 0.2               | 0.8        |
| 0.75      | 0    | 0.1               | 0.9        |
| 0.8       | 0    | 0                 | 1          |
| 0.85      | 0.7  | 0                 | 0.3        |
| 0.9       | 1    | 0                 | 0          |
| 0.95      | 1    | 0                 | 0          |

Here, we can see that 20% of the simulations for threshold values 0.15, 0.4, 0.45, and 0.7 hit the 5000 generation cap implying these runs were still evolving rather than stabilizing, while it is 10% for 0.5, 0.55, and 0.75. These thresholds are indicators that these cellular populations have a greater chance at possibly persisting for significantly longer than 5000 generations. Threshold 0.85 has 70% of runs completely dying off, while 0.9 and 0.95 completely die off.


![[./Graphs/strip_plot_max_generation.png|500]]

For an overall view of how every run compares to one another with their median.

One simulation at threshold 0.85 nearly reached total annihilation from a starting population of 8511 to 18 to 6 cells. It's unclear what was the exact arrangement of those cells, but the configuration allowed the survivors to slowly rebuild into a stable population and eventually freezing out after about 1140 generations. This just goes to show that even when a population is facing imminent collapse, it is possible for it to bounce back unpredictably.


In short, cell populations that are sparsely or gratuitously populated stabilize sooner than cell populations that are decently populated.

![[./Graphs/strip_plot_final_populations.png|500]]

Here we can see that the curve of the medians of the final populations falls in line with a similar distribution as the maximum generations. Although what happens in the threshold populations near the ceiling of this curve appears chaotic and wildly unpredictable, they have significantly greater chance of populating and perpetuating. It is also worth noting that this sort of curve shape is a known qualitative phenomenon in fields studying cellular automata, indicating there is some density the population needs to maintain to thrive.


All in all, it appears the threshold bands between 0.15 and 0.70, with an emphasis from our table of values 0.40 through 0.55, allow for the most likelihood for a simulation run to exceed a 5000 generation limit within an n x n grid where n=100.



Future Tasks

Some things I think would be nice, or neat, or whatever else, would be to include a Command Line Interface to allow for easier control over the simulations. A few things that would helpful is being able to manipulate parameters for the simulation like grid size, max generations and the removal of the limit (which could be a nifty little screensaver when render=True. I suppose in that case, also being able to change the render colors), whether to do a selection of threshold values or just one, and boundary handling adjusting (so its not permanently set to wrap around) to name a few.

The save file hierarchy could be adjusted as well to better sort data:
Game of Life.py
Runs
|----Grid 100
|--------Threshold 0.05
|------------data.csv
|------------data.csv
|--------Threshold 0.10
|------------data.csv
|--------Etc...
|----Grid 200
|--------Threshold 0.25
|------------data.csv

But this would of course alter the data pipeline for analysis, so perhaps it should remain as is for now, since current analysis scripts have no preference about file hierarchy so long as all the data for a grid sized is contained in one location.

I thought it would be interesting to also implement analysis for Shannon Entropy. It could simply be calculated from the dataset as is, but requires further investigation. Same can be said for the number of clusters per each run/threshold value.
