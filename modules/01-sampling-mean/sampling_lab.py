"""STAT C1000 | Shasta College. See LICENSE-el-camino.txt."""
import math
import numpy as np
import matplotlib.pyplot as plt
from io import BytesIO
from IPython.display import display, Markdown, Image

NAVY, TEAL, RED = "#17334E", "#08776B", "#AC401C"
QUIZ, WAIT, NORMAL, BIMODAL = MODELS = ("Quiz scores", "Waiting times", "Normal", "Bimodal")
SIZES = (1, 2, 5, 10, 20, 30, 50, 80)
COMPARE = (1, 5, 30, 80)


def parameters(model):
    return {QUIZ: (5, math.sqrt(5)), WAIT: (10, 10),
            NORMAL: (0, 1), BIMODAL: (0, 1)}[model]


def draw(model, n, repeats=10000, seed=2027):
    rng = np.random.default_rng(seed)
    shape = (repeats, n)
    if model == QUIZ:
        x = 2*rng.integers(1, 5, size=shape)
    elif model == WAIT:
        x = rng.exponential(10, shape)
    elif model == NORMAL:
        x = rng.normal(size=shape)
    elif model == BIMODAL:
        # Equal mixture with variance 0.96**2 + 0.28**2 = 1.
        x = rng.choice([-.96, .96], shape) + rng.normal(0, .28, shape)
    else:
        raise ValueError(model)
    return x[0].copy(), x.mean(axis=1)


def quiz():
    scores = np.arange(2, 9, 2)
    grid = (scores[:, None] + scores)/2
    lines = ["**All 16 sample means** · Rows give the first score and columns give the second.",
             "", "| First / second | 2 | 4 | 6 | 8 |", "|---|---:|---:|---:|---:|"]
    for x, row in zip(scores, grid):
        lines.append(f"| {x} | " + " | ".join(f"{m:g}" for m in row) + " |")
    lines += ["", "**Exact sampling distribution**", "",
              "| Sample mean | Frequency | Probability |", "|---:|---:|---:|"]
    for m, count in zip(*np.unique(grid, return_counts=True)):
        lines.append(f"| {m:g} | {count} | {count/16:.2%} |")
    lines += ["", f"Mean of all 16 means = **{grid.mean():g}** · Standard deviation = **{grid.std():.3f}** points."]
    display(Markdown(chr(10).join(lines)))


def _png_image(fig):
    """Render before closing so a live Matplotlib canvas is never required."""
    try:
        with BytesIO() as buffer:
            fig.savefig(buffer, format="png", dpi=115, facecolor="white",
                        transparent=False, bbox_inches="tight")
            payload = buffer.getvalue()
        return Image(data=payload, format="png", width=round(95*fig.get_figwidth()))
    finally:
        plt.close(fig)


def _display_png(fig):
    display(_png_image(fig))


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



def show_run(model=QUIZ, n=2, repeats=10000, seed=2027):
    mu, sigma = parameters(model)
    sample, means = draw(model, n, repeats, seed)
    first = ", ".join(f"{x:g}" if model == QUIZ else f"{x:.2f}" for x in sample[:5])
    if n > 5:
        first += ", …"
    display(Markdown(
        f"**First sample** ($n={n}$): {first} &nbsp; → &nbsp; "
        rf"$\bar x={means[0]:.2f}$" + (f" (using all {n} values)" if n > 5 else "") + "\n\n"
        f"**{repeats:,} samples** × **{n} observations** → **{repeats:,} sample means**\n\n"
        "| Distribution | Mean | Standard deviation |\n|---|---:|---:|\n"
        rf"| Population | $\mu={mu:g}$ | $\sigma={sigma:.3f}$ |" + "\n"
        rf"| Sample means · theory | $\mu_{{\bar X}}={mu:g}$ | $\sigma_{{\bar X}}=\sigma/\sqrt{{{n}}}={sigma/math.sqrt(n):.3f}$ |" + "\n"
        f"| Sample means · simulation | {means.mean():.3f} | {means.std(ddof=1):.3f} |"))
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 3.6), layout="constrained")
    if model == QUIZ:
        a.bar([2,4,6,8], [25]*4, width=.65, color=NAVY)
        vals, counts = np.unique(means, return_counts=True)
        b.bar(vals, 100*counts/repeats, width=min(.65, 1.65/n), color=TEAL)
        lim, ticks, label = (1.5,8.5), range(2,9), "score (points)"
        note = "Each score has probability 25%. Each bar on the right represents one possible mean."
    elif model == WAIT:
        edges = np.arange(0, 40.01, .5)
        a.bar(edges[:-1], -100*np.diff(np.exp(-edges/10)), width=.5, align="edge",
              color=NAVY, edgecolor="white", linewidth=.35)
        _wait_hist(b, means)
        lim, ticks, label = (0,40), range(0,41,10), "wait (minutes)"
        note = "Both graphs show 0 to 40 minutes. Calculations include all values, even those above 40 minutes."
    else:
        edges = np.linspace(-4,4,161)
        def cdf(x):
            if model == NORMAL:
                return .5 + .5*math.erf(x/math.sqrt(2))
            return .5 + .25*sum(math.erf((x-m)/(.28*math.sqrt(2))) for m in (-.96,.96))
        a.bar(edges[:-1], 100*np.diff([cdf(x) for x in edges]), width=.05, align="edge", color=NAVY)
        b.bar(edges[:-1], 100*np.histogram(means, edges)[0]/repeats, width=.05, align="edge", color=TEAL)
        lim, ticks, label = (-4,4), range(-4,5,2), "value"
        note = "Both graphs show −4 to 4. Calculations include all values."
    _finish(a, model + "  |  Population", "One "+label, "Probability per bin (%)", lim, ticks, mu)
    _finish(b, f"Sample means  |  n = {n}", "Mean "+label, "Means per bin (%)", lim, ticks, mu)
    _display_png(fig)
    display(Markdown(f"*Dashed lines mark the population mean ({mu:g}). Vertical scales may differ. {note}*"))


def explore():
    """Optional controls. The notebook also contains a plain Python comparison."""
    try:
        import ipywidgets as w
    except ImportError:
        print("Controls unavailable. Contact your instructor.")
        show_run()
        return
    common = dict(style={"description_width":"105px"}, layout=w.Layout(width="330px", max_width="100%"))
    pop = w.Dropdown(description="Population", options=MODELS, value=QUIZ, **common)
    size = w.Dropdown(description="Sample size n", options=SIZES, value=2, **common)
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




LAB_VERSION = "2.1"  # Notebook compatibility
PATCH_VERSION = "2.1.4"
REPS = (100, 1000, 10000)


def experiment_rows(change, seed=2027):
    """Each B comparison uses prefixes of the same run of 10,000 means."""
    if change == "B":
        means = draw(WAIT, 5, 10000, seed)[1]
        return [(5, b, means[:b]) for b in REPS]
    if change == "n":
        return [(n, 10000, draw(WAIT, n, 10000, seed)[1]) for n in COMPARE]
    raise ValueError("Choose B or n")


def table(rows, change, accessible=False):
    extra = " P10 | Median | P90 |" if accessible else ""
    lines = [f"| {change} | Simulated mean | Theoretical mean | Simulated SD | Theoretical SD |" + extra,
             "|---:|---:|---:|---:|---:|" + ("---:|"*3 if accessible else "")]
    for n,b,x in rows:
        label = f"{b:,}" if change == "B" else str(n)
        line = f"| {label} | {x.mean():.3f} | 10.000 | {x.std(ddof=1):.3f} | {10/math.sqrt(n):.3f} |"
        if accessible:
            line += "".join(f" {v:.2f} |" for v in np.percentile(x, [10,50,90]))
        lines.append(line)
    return "\n".join(lines)


def _comparison_outputs(change, seed):
    rows = experiment_rows(change, seed)
    summary = Markdown(table(rows, change))
    vary_b = change == "B"
    shape = (1,3) if vary_b else (2,2)
    fig, axes = plt.subplots(*shape, figsize=(10,3.2 if vary_b else 5.7),
                             layout="constrained", sharey=True)
    for ax,(n,b,x) in zip(axes.flat, rows):
        _wait_hist(ax,x)
        label = f"B = {b:,}" if vary_b else f"n = {n}"
        _finish(ax, label, "Mean wait (minutes)", "Means per bin (%)",
                (0,40), range(0,41,10), 10)
    axes.flat[0].set_ylim(0,max(bar.get_height() for ax in axes.flat for bar in ax.patches)*1.1)
    fig.suptitle("Waiting times  |  "+("5 visitors per sample" if vary_b else "10,000 samples per panel"),
                 color=NAVY,weight="bold")
    return summary, _png_image(fig)


def comparison(change, seed=2027, *, live=False):
    # Send both outputs directly to the notebook, including the initial plot.
    summary, chart = _comparison_outputs(change, seed)
    handles = [display(obj, display_id=True) if live else display(obj)
               for obj in (summary, chart)]
    display(Markdown("*Within this experiment the axes match. Each bar spans half a minute. "
                     "The dashed line marks 10 minutes. All waits count, including those beyond the plot.*"))
    return handles if live else None


def experiment(change):
    try:
        import ipywidgets as w
    except ImportError:
        comparison(change)
        return
    button = w.Button(description="Draw again",icon="refresh",tooltip="Repeat all panels with fresh samples")
    if change == "B":
        # Use direct cell output instead of capturing images inside Output.
        display(button)
        handles = comparison(change, live=True)
        current_seed = 2027
        def redraw_b(event):
            nonlocal current_seed
            current_seed += 1
            button.disabled = True
            try:
                outputs = _comparison_outputs(change, current_seed)
                for handle, obj in zip(handles, outputs):
                    if handle is None:
                        display(obj)
                    else:
                        handle.update(obj)
            finally:
                button.disabled = False
        button.on_click(redraw_b)
        return
    out = w.Output()
    seed = 2027
    def update(event=None):
        nonlocal seed
        if event is not None:
            seed += 1
        with out:
            out.clear_output(wait=True)
            comparison(change, seed)
    button.on_click(update)
    display(button, out)
    update()


def check():
    display(Markdown(
        "**Check your reasoning.** Each mean uses one sample. With 10,000 samples of size 20, "
        "there are 10,000 means and 200,000 individual waits. Changing the number of repetitions "
        "helps estimate the shape more precisely. Increasing the sample size from 5 to 20 "
        "divides the standard error by two, from about 4.47 to 2.24 minutes. "
        "The underlying waits still have a long right tail."))
