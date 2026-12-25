"""STAT C1000. Simulations of sample means.

The opening experiment builds on the El Camino fair-die activity, with new
simulation, controls, plots and text outputs. See LICENSE-el-camino.txt.
"""
import math
import numpy as np
import matplotlib.pyplot as plt
from IPython.display import display, Markdown

NAVY, TEAL, RED = "#17334E", "#08776B", "#AC401C"
DIE, WAIT = "Fair die", "Waiting times"
SIZES = (1, 5, 20, 80)


def parameters(model):
    if model == DIE:
        return 3.5, math.sqrt(35/12)
    if model == WAIT:
        return 10.0, 10.0
    raise ValueError("Select a fair die or waiting times.")


def draw(model, n, repeats=10000, seed=2027):
    """Each row is an independent sample. Keep one mean per row."""
    rng = np.random.default_rng(seed)
    if model == DIE:
        observations = rng.integers(1, 7, size=(repeats, n))
    elif model == WAIT:
        observations = rng.exponential(scale=10.0, size=(repeats, n))
    else:
        raise ValueError(model)
    return observations[0], observations.mean(axis=1)


def one_sample():
    sample, means = draw(DIE, 5, 1)
    print("Five independent rolls:", ", ".join(str(x) for x in sample))
    print(f"One sample mean = {sample.sum()} / 5 = {means[0]:.2f}")
    print("That sample contributes ONE value to a distribution of means.")


def _finish(ax, title, xlabel, ylabel, lim, ticks, mu):
    ax.axvline(mu, ls="--", lw=1.6, color=RED, zorder=4)
    ax.set_title(title, loc="left", fontsize=12, weight="bold", color=NAVY, pad=10)
    ax.set(xlim=lim, xticks=ticks, xlabel=xlabel, ylabel=ylabel)
    ax.set_ylim(bottom=0)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color("#A3B0BB")
    ax.tick_params(colors=NAVY, labelsize=9, length=3)
    ax.grid(axis="y", color="#DEE6EA", lw=.7)
    ax.set_axisbelow(True)


def _wait_hist(ax, means):
    # Same bin width for every n. Use all repetitions as the denominator.
    edges = np.arange(0, 40.01, 0.5)
    counts = np.histogram(means, bins=edges)[0]
    ax.bar(edges[:-1], counts*100/len(means), width=.5, align="edge",
           color=TEAL, edgecolor="white", linewidth=.35)


def show_run(model=DIE, n=5, repeats=10000, seed=2027):
    """Show a population and one simulated sampling distribution."""
    mu, sigma = parameters(model)
    sample, means = draw(model, n, repeats, seed)
    first = ", ".join(f"{x:.1f}" if model == WAIT else str(x) for x in sample[:5])
    if n > 5:
        first += ", …"
    unit = " minutes" if model == WAIT else ""
    print(f"One sample (n = {n}): {first}   |   Mean of all {n} = {means[0]:.2f}{unit}")
    print(f"{repeats:,} samples, each with {n} observations  →  {repeats:,} sample means")
    print(f"Population mean = {mu:.2f}    Population SD = {sigma:.3f}")
    print(f"Mean of means = {means.mean():.3f}    SD of means = {means.std(ddof=1):.3f}")
    print(f"Theoretical standard error = {sigma:.3f} / √{n} = {sigma/math.sqrt(n):.3f}{unit}")
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 3.6), layout="constrained")
    if model == DIE:
        a.bar(range(1,7), [100/6]*6, width=.75, color=NAVY)
        # Align bins to possible values for a single roll and for five rolls.
        step = {1:1.0, 5:.2, 20:.1, 80:.05}[n]
        edges = np.arange(1, 6 + step*.5, step) - step/2
        # For n=20 and 80 the bin width spans several possible lattice points.
        # Offset by half a lattice step to avoid putting means on a boundary.
        if n >= 20:
            edges = np.arange(1, 6.00001, step) - .5/n
        edges = np.append(edges, edges[-1] + step)
        counts = np.histogram(means, bins=edges)[0]
        assert counts.sum() == repeats
        b.bar(edges[:-1]+step/2, counts*100/repeats, width=step*.88, color=TEAL)
        _finish(a, "Population", "One die roll", "Probability (%)", (.5,6.5), range(1,7), mu)
        _finish(b, f"Sample means  |  n = {n}", "Mean of rolls", "Means per bin (%)",
                (.5,6.5), range(1,7), mu)
        print("Each face has probability 1/6. The right plot uses bins of width "
              f"{step:g}. Compare horizontal spread.")
    else:
        edges = np.arange(0, 40.01, .5)
        a.bar(edges[:-1], -100*np.diff(np.exp(-edges/10)), width=.5, align="edge",
              color=NAVY, edgecolor="white", linewidth=.35)
        _wait_hist(b, means)
        _finish(a, "Population", "One wait (minutes)", "Probability per bin (%)",
                (0,40), range(0,41,10), mu)
        _finish(b, f"Sample means  |  n = {n}", "Mean wait (minutes)", "Means per bin (%)",
                (0,40), range(0,41,10), mu)
        print(f"Above 40 min, outside plots: population {100*math.exp(-4):.2f}%, "
              f"sample means {100*np.mean(means>40):.2f}%. All values enter the summaries.")
    q = np.percentile(means, [10, 50, 90])
    print(f"10th, 50th and 90th percentiles of the means: {q[0]:.2f}, {q[1]:.2f}, {q[2]:.2f}.")
    print(f"Dashed lines mark the population mean ({mu:g}). Vertical scales may differ.")
    display(fig)
    plt.close(fig)


def explore():
    """Optional controls. The notebook also contains a plain Python comparison."""
    try:
        import ipywidgets as w
    except ImportError:
        print("Controls unavailable. Use the comparisons in the next section.")
        show_run()
        return
    common = dict(style={"description_width":"105px"}, layout=w.Layout(width="330px", max_width="100%"))
    pop = w.Dropdown(description="Population", options=[DIE, WAIT], value=DIE, **common)
    size = w.Dropdown(description="Sample size n", options=SIZES, value=5, **common)
    reps = w.Dropdown(description="Repetitions B", options=[100,1000,10000], value=10000, **common)
    rerun = w.Button(description="Draw again", icon="refresh", tooltip="Use a fresh random seed")
    out = w.Output()
    seed = [2027]

    def update(change=None):
        with out:
            out.clear_output(wait=True)
            show_run(pop.value, size.value, reps.value, seed[0])

    def redraw(button):
        seed[0] += 1
        update()
    for ctrl in (pop, size, reps):
        ctrl.observe(update, names="value")
    rerun.on_click(redraw)
    display(w.VBox([pop, size, reps, rerun]), out)
    update()


def results():
    rows=[]
    for model in (DIE, WAIT):
        for n in SIZES:
            for repeats in ((100, 10000) if n == 5 else (10000,)):
                means = draw(model, n, repeats)[1]
                lo, med, hi = np.percentile(means,[10,50,90])
                rows.append((model,n,repeats,means.mean(),means.std(ddof=1),
                             parameters(model)[1]/math.sqrt(n),lo,med,hi))
    return rows


def comparison_text():
    lines = []
    rows = results()
    for model in (DIE, WAIT):
        lines.extend([f"### {model}", "",
                      "| n | B | Mean of means | SD of means | True SE | P10 | Median | P90 |",
                      "|---:|---:|---:|---:|---:|---:|---:|---:|"])
        for m,n,r,avg,sd,se,lo,med,hi in rows:
            if m == model:
                lines.append(f"| {n} | {r:,} | {avg:.3f} | {sd:.3f} | {se:.3f} | {lo:.2f} | {med:.2f} | {hi:.2f} |")
        lines.append("")
    return "\n".join(lines)


def compare():
    display(Markdown(comparison_text()))
    fig, axes = plt.subplots(2, 2, figsize=(9.0, 5.7), layout="constrained", sharey=True)
    for ax,n in zip(axes.flat,SIZES):
        means=draw(WAIT, n)[1]
        _wait_hist(ax, means)
        _finish(ax, f"n = {n}    |    SE = {10/math.sqrt(n):.2f} min",
                "Mean wait (minutes)", "Means per bin (%)", (0,40), range(0,41,10), 10)
    highest = max(bar.get_height() for ax in axes.flat for bar in ax.patches)
    axes[0, 0].set_ylim(0, math.ceil(highest * 1.08))
    fig.suptitle("Mean wait across 10,000 samples of each size", weight="bold", color=NAVY)
    display(fig)
    plt.close(fig)
    print("All four plots use the same scales. Each bar covers half a minute.")
    print("The dashed line marks 10 minutes. Values above 40 are included in the tables.")
    print("The distribution starts with a long right tail. As n grows, the means")
    print("cluster more tightly around 10 and their distribution becomes more symmetric.")


def check():
    display(Markdown(
        "**Check your reasoning.** Each mean uses one sample. With 10,000 samples of size 20, "
        "there are 10,000 means and 200,000 individual waits. Changing the number of repetitions "
        "helps estimate the shape more precisely. Increasing the sample size from 5 to 20 "
        "divides the standard error by two, from about 4.47 to 2.24 minutes. "
        "The underlying waits still have a long right tail."))
