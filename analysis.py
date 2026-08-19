# -*- coding: utf-8 -*-

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import glob

GENERATION_CAP = 5000  # must match max_generations used when the runs were generated

files = glob.glob('runs/100/*.csv')

dfs = []
for f in files:
    df = pd.read_csv(f)

    df['thresh'] = float('0.' + f.split('threshold-')[1].split('-')[0][1:])
    df['run'] = f.split('threshold-')[1].split('-')[1][0:]

    dfs.append(df)

data = pd.concat(dfs, ignore_index=True)

th_values = sorted(data['thresh'].unique())

# ---------------------------------------------------------------------
# Per-run summary: max generation reached + whether it stabilized
# before hitting the generation cap, vs. got cut off still fluctuating.
# ---------------------------------------------------------------------
run_summaries = []
for d in dfs:
    last_pop = d['population'].iloc[-1]
    max_gen_reached = d['generation'].max()
    thresh = d['thresh'].iloc[0]
    run = d['run'].iloc[0]
    
    #Check whether or not a run had reached the Generation Cap. 
    stopped_early = max_gen_reached < (GENERATION_CAP - 1)

    if stopped_early and last_pop == 0:
        outcome = 'died'
    elif stopped_early and last_pop > 0:
        outcome = 'survived_stable'
    else:
        outcome = 'still_fluctuating'


    run_summaries.append({
        'thresh': thresh,
        'run': run,
        'final_population': last_pop,
        'max_generation': max_gen_reached,
        'stopped_early': stopped_early,   # True = stabilized before 
        'outcome': outcome,
    })

run_summaries = pd.DataFrame(run_summaries)

run_summaries["rank"] = run_summaries.groupby("thresh")["max_generation"].rank(method="dense", ascending=False)



# ---------------------------------------------------------------------
# Stats per threshold: mean/median/std/IQR of max_generation
# ---------------------------------------------------------------------


# gen_stats = (
#     run_summaries
#     .groupby('thresh')['max_generation']
#     .quantile([0.75, 0.25])
#     .agg(mean='mean', median='median', iqr=np.subtract.reduce)
#     .reset_index()
#     .round(2)
# )

gen_stats = (
    run_summaries
    .groupby('thresh')['max_generation']
    .agg(
        mean='mean',
        median='median',
        q25=lambda x: x.quantile(0.25),
        q75=lambda x: x.quantile(0.75),
    )
    .reset_index()
)

gen_stats['iqr'] = gen_stats['q75'] - gen_stats['q25']
gen_stats = gen_stats.round(2)


gen_stats["rank"] = gen_stats["median"].rank(method="dense", ascending=False)




# Fraction of replicates per threshold falling into each outcome category
outcome_rates = (
    run_summaries
    .groupby('thresh')['outcome']
    .value_counts(normalize=True)
    .unstack(fill_value=0)
    .round(2)
)

print(outcome_rates)



# ---------------------------------------------------------------------
# Stats per threshold: fraction of replicates that stabilized vs. capped out
# ---------------------------------------------------------------------

stability_rate = (
    run_summaries
    .groupby('thresh')['stopped_early']
    .mean()  # mean of a boolean column = fraction True
    .reset_index()
    .rename(columns={'stopped_early': 'frac_stabilized'})
)

print(gen_stats)
print(stability_rate)

# ---------------------------------------------------------------------
# Plot 1: median max generation per threshold, with std error bars
# ---------------------------------------------------------------------
plt.figure()
plt.errorbar(
    gen_stats['thresh'],
    gen_stats['median'],
    yerr=[gen_stats['median'] - gen_stats['q25'], gen_stats['q75'] - gen_stats['median']],
    marker='o',
    capsize=3,
)
plt.title("Median Max Generation Reached per Threshold (±IQR)")
plt.xlabel("Initial Population Threshold")
plt.ylabel("Median Max Generation")
plt.tight_layout()
plt.savefig('median_max_generation.png', dpi=150)
plt.show()

# ---------------------------------------------------------------------
# Plot 2: fraction of replicates that stabilized before the cap, per threshold
# ---------------------------------------------------------------------
plt.figure()
plt.plot(stability_rate['thresh'], stability_rate['frac_stabilized'], marker='o')
plt.title("Fraction of Simulations That Didn't Stabilize Before Generation Cap")
plt.xlabel("Initial Population Threshold")
plt.ylabel(f"Fraction stabilized (of {run_summaries.groupby('thresh').size().iloc[0]} Simulations)")
plt.ylim(0.75, 1.05)
plt.tight_layout()
plt.savefig('stabilization_rate.png', dpi=150)
plt.show()


# ---------------------------------------------------------------------
# Plot 3: log scale of every simulation and the median of those runs per threshold
# ---------------------------------------------------------------------
plt.figure()

for t in th_values:
    y = run_summaries.loc[run_summaries['thresh'] == t, 'max_generation'].to_numpy()
    y_plot = np.clip(y, 1, None)          # avoid log(0) for runs that died at gen 0
    plt.scatter(t*np.ones(len(y_plot)), y_plot, alpha=0.5, color='tab:blue')
    plt.scatter(t, np.median(y_plot), color='black', marker='_', s=200, zorder=3)
 
plt.yscale('log')
plt.title("Max Generation per Simulation by Threshold (log scale, median in black)")
plt.xlabel("Initial Population Threshold")
plt.ylabel("Max Generation Reached (log scale)")
plt.tight_layout()
plt.savefig('strip_plot_max_generation.png', dpi=150)
plt.show()


# ---------------------------------------------------------------------
# Plot 4: fraction of replicates that stabilized before the cap, per threshold
# ---------------------------------------------------------------------


plt.figure()
 

for t in th_values:
    y = run_summaries.loc[run_summaries['thresh'] == t, 'final_population'].to_numpy()
    y_plot = np.clip(y, 1, None)
    plt.scatter(t*np.ones(len(y_plot)), y_plot, alpha=0.5, color='tab:blue')
    plt.scatter(t, np.median(y_plot), color='black', marker='_', s=200, zorder=3)
 
# plt.yscale('log')
plt.title("Final Population per Simulation by Threshold (median in black)")
plt.xlabel("Initial Population Threshold")
plt.ylabel("Final Population")
plt.tight_layout()
plt.savefig('strip_plot_final_populations.png', dpi=150)
plt.show()




# ---------------------------------------------------------------------
# Plotting cluster counts per threshold.
# ---------------------------------------------------------------------

# for t in th_values:
#     plt.figure()
#     for d in dfs:
#             if d['thresh'].iloc[0] == t:
#                 plt.plot(
#                     d['generation'],
#                     d['num_clusters'],
#                     alpha=0.3,
#                     linewidth=1
#                     )
#                 plt.title(f"Ensemble of Number of Clusters Per Generation of Threshold {str(t)}")
#                 plt.xlabel("Generations")
#                 plt.ylabel("Number of Clusters")
#                 plt.tight_layout()
        
    
    
    