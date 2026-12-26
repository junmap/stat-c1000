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


def generate(model, n, repeats, seed=None):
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
    return x


def draw(model, n, repeats=10000, seed=2027):
    x = generate(model, n, repeats, seed)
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




LAB_VERSION = "2.2"  # Notebook compatibility
PATCH_VERSION = "2.2.4"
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
        _finish(ax, label, "Mean gap (minutes)", "Means per bin (%)",
                (0,40), range(0,41,10), 10)
        if not vary_b:
            ax.axvline(15, color="#613991", lw=1.7, zorder=5)
            ax.set_xticks([0, 10, 15, 20, 30, 40])
    axes.flat[0].set_ylim(0,max(bar.get_height() for ax in axes.flat for bar in ax.patches)*1.1)
    fig.suptitle("Waiting times  |  "+("5 gaps per sample" if vary_b else "10,000 samples per panel"),
                 color=NAVY,weight="bold")
    return summary, _png_image(fig)


def comparison(change, seed=2027, *, live=False):
    # Send both outputs directly to the notebook, including the initial plot.
    summary, chart = _comparison_outputs(change, seed)
    handles = [display(obj, display_id=True) if live else display(obj)
               for obj in (summary, chart)]
    reference = "" if change == "B" else "The solid purple line marks the 15-minute threshold. "
    display(Markdown("*Within this experiment the axes match. Each bar spans half a minute. "
                     f"The dashed line marks the population mean of 10 minutes. {reference}The graphs stop at 40 minutes. Calculations include all values.*"))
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
    display(Markdown(r"""### Check Your Reasoning

**1. How many sample means and individual waits are generated?**

- **10,000 sample means.** Each of the $B=10{,}000$ samples produces one mean.
- **200,000 individual waits.** Each sample contains $n=20$ gaps between arrivals, so $10{,}000 \times 20 = 200{,}000$.

**2. Which change halves the standard error?**

**Increase the sample size from 5 to 20.** The standard error is $\sigma/\sqrt{n}$, and the population standard deviation is 10 minutes.

| Waiting times per sample | Standard error (minutes) |
|---:|---:|
| 5 | $10/\sqrt{5} \approx 4.47$ |
| 20 | $10/\sqrt{20} \approx 2.24$ |

Quadrupling $n$ doubles $\sqrt{n}$, so the standard error is cut in half. Increasing $B$ from 100 to 10,000 generally makes the simulation estimates more stable. The theoretical standard error stays the same.

**3. Does increasing the sample size make individual waits normally distributed?**

**No.** Individual gaps between arrivals remain right-skewed. As $n$ grows, the distribution of the **sample means** becomes more nearly normal."""))


def starbucks_solution():
    display(Markdown(r"""### Check Your Reasoning

**1. Interpretation. Which result is more surprising?**

**Student B’s.** If arrivals still average six per hour, an average gap above 15 minutes is much more unusual across 80 waits than across 5.

**2. Spread. How much does the standard error change?**

Both sampling distributions have a mean of 10 minutes. Their spreads differ.

| Student | Waiting times per sample | Standard error (minutes) |
|---|---:|---:|
| A | 5 | $10/\sqrt{5} \approx 4.47$ |
| B | 80 | $10/\sqrt{80} \approx 1.12$ |

Student B’s sample is 16 times as large, so its standard error is **one-fourth** as large. A single long gap has less influence on an average of 80 waits.

**3. Standardization. How unusual is each sample mean?**

Use the standard error of the sample mean to calculate its z-score.

$$
z=\frac{\bar{x}-\mu}{\sigma/\sqrt{n}}
$$

For this comparison, use the 15-minute threshold for both students.

**Student A** ($n=5$)

$$
z_A=\frac{15-10}{10/\sqrt{5}}\approx 1.12
$$

**Student B** ($n=80$)

$$
z_B=\frac{15-10}{10/\sqrt{80}}\approx 4.47
$$

In both cases, 15 minutes is 5 minutes above the population mean. That difference puts Student A’s average **1.12 standard errors** above the mean and Student B’s average **4.47 standard errors** above it.

Under the assumed model, an average of 15 minutes is much more unusual for Student B. Student B’s report of an average above 15 minutes gives stronger evidence that arrivals may have slowed.

In the first run of Section 4B, none of the 10,000 averages for $n=80$ exceeded 15 minutes. A result can be rare enough to be missing from a simulation and still be possible.

A z-score measures distance in standard errors. For $n=5$, the sampling distribution is still right-skewed, so a standard normal table would give an unreliable estimate of the tail probability.

**4. Shape. How does the distribution change?**

For $n=5$, the sample means still have a noticeable right tail. For $n=80$, the distribution of sample means is more nearly bell-shaped, as the Central Limit Theorem predicts. **Individual waiting times remain right-skewed.**"""))


def exit_solution():
    display(Markdown(r"""**One possible response**

Drawing 10,000 samples gives a clearer picture of the sampling distribution for $n=5$. Each average still uses only five waits, so the right tail remains visible. Increasing the number of waits **in each sample** makes the distribution of the averages more nearly normal."""))


# Section 3B. The live animation uses the same population models as Section 3A.
from PIL import Image as PILImage, ImageDraw, ImageFont
from matplotlib.font_manager import findfont, FontProperties
from functools import lru_cache


navy='#11324b'
ink='#173951'
muted='#466477'
blue='#2a6494'
teal='#00786f'
orange='#b74416'
gold='#ffb445'
white='#ffffff'
paths=[findfont(FontProperties(family='DejaVu Sans',weight=w)) for w in ('normal','bold')]
@lru_cache(None)
def font(size,b):
    return ImageFont.truetype(paths[int(b)],size)

def bounds(model,rows):
    if model==QUIZ:return (2,8,1)
    if model==WAIT:
        upper=max(40,math.ceil(rows.max(initial=0)/10)*10)
        step=10 if upper<=80 else 20 if upper<=160 else 40
        return 0,math.ceil(upper/step)*step,step
    high=max(4,math.ceil(np.abs(rows).max(initial=0)))
    return -high,high,1 if high<=4 else 2

def scene(model,rows,phase=1,limits=None):
    size=rows.shape[1]
    mu,sd=parameters(model)
    lo,hi,tick=limits or bounds(model,rows)
    def X(a):return round(408+(float(a)-lo)*750/(hi-lo))
    im=PILImage.new('RGB',(1280,800),'#eef4f6')
    d=ImageDraw.Draw(im)
    def t(x,y,s,size=20,col=ink,b=False,anchor='lm'):
        d.text((x,y),str(s),font=font(size,b),fill=col,anchor=anchor)
    def rect(x,y,x2,y2,c,r=0):
        d.rounded_rectangle((x,y,x2,y2),radius=r,fill=c)
    def line(x,y,x2,y2,c='#b6c9d2',w=2):
        d.line((x,y,x2,y2),fill=c,width=w)
    def dot(x,y,r,c,txt=None):
        d.ellipse((x-r,y-r,x+r,y+r),fill=c,outline=white,width=1 if r<5 else 2)
        if txt is not None:t(x,y-1,txt,17,white,True,'mm')
    def ease(a):
        a=max(0,min(a,1))
        return a*a*(3-2*a)
    def axis(y):
        line(365,y,1200,y,muted)
        for j in range(lo,hi+1,tick):
            x=X(j)
            line(x,y,x,y+6,muted)
            t(x,y+21,j,17,muted,False,'mm')
    moving=len(rows)>0 and phase<1
    n=len(rows)-int(moving)
    vals=rows[-1] if len(rows) else []
    means=rows[:n].mean(axis=1)

    if model==QUIZ:
        centers=np.arange(3*size+1)*2/size+2
        index=lambda v: np.rint((v-2)*size/2).astype(int)
        width=min(58,750/(3*size))
    else:
        groups=min(240,max(60,hi)) if model==WAIT else 80
        edges=np.linspace(lo,hi,groups+1)
        centers=(edges[1:]+edges[:-1])/2
        index=lambda v: np.clip(np.searchsorted(edges,v,side="right")-1,0,groups-1)
        width=750/groups
    freq=np.bincount(index(means),minlength=len(centers))
    latest=rows[-1].mean() if len(rows) else None
    if moving:freq[index(latest)]+=1
    ymax=max(4,int(freq.max()))
    if moving:freq[index(latest)]-=1
    half=max(1,round(width*.44))
    rect(0,0,1280,89,navy)
    t(34,25,'SHASTA COLLEGE     /     STAT C1000',15,'#9cdad2',True)
    t(33,59,'From observations to averages',31,white,True)
    t(1243,44,f'{n:,}  sample mean'+('' if n==1 else 's')+' plotted',23,white,True,'rm')
    for y,h,i,a,cap in [(105,178,'01',model,'POPULATION'),(296,204,'02','One sample','INDEPENDENT DRAWS'),(513,269,'03','Sample means','FREQUENCY')]:
        rect(18,y,1261,y+h,white,16)
        t(40,y+28,i+'   /   '+cap,15,teal,True)
        t(39,y+62,a,26,navy,True)
    unit=' min' if model==WAIT else ' pts' if model==QUIZ else ''
    t(40,205,f'Mean   μ = {mu:g}'+unit,19,muted)
    t(40,238,f'SD   σ = {sd:.3f}'+unit,19,muted)
    if model==QUIZ:
        for j in (2,4,6,8):
            x=X(j)
            rect(x-54,155,x+54,240,blue,6)
            t(x,138,'25%',18,blue,True,'mm')
        def start(v):return 194
    else:
        grid=np.linspace(lo,hi,751)
        if model==NORMAL:pdf=np.exp(-grid**2/2)
        elif model==WAIT:pdf=np.exp(-grid/10)
        else:pdf=sum(np.exp(-.5*((grid-u)/.28)**2) for u in [-.96,.96])
        height=98*pdf/pdf.max()
        coords=[(408+i,240-int(y)) for i,y in enumerate(height)]
        d.polygon([(408,240)]+coords+[(1158,240)],fill='#c6e0ef')
        d.line(coords,fill=blue,width=4)
        def start(v):return coords[min(750,max(0,X(v)-408))][1]
        t(1186,129,'Density',16,muted,False,'rm')
    axis(241)
    t(40,396,f'n = {size} '+('observation' if size==1 else 'observations'),19,muted)
    t(40,431,'With replacement' if model==QUIZ else 'One mean per sample',17,muted)
    axis(458)
    if len(rows):
        m=latest
        if size<=5:
            parts=[str(int(v)) if model==QUIZ else f'{v:.2f}' if v>=0 else f'({v:.2f})' for v in vals]
            formula='( '+' + '.join(parts)+' ) ÷ '+str(size)
        else:formula=f'Sum of {size} values    {vals.sum():.2f}'
        if phase>=.61:
            if size>5:formula+=f'    /    {size}'
            formula+=('   →   ' if size>5 else '    ≈   ' if model!=QUIZ else '    =   ')+f'{m:.2f}'
        if phase>=.34:t(782,323,formula,20,orange,True,'mm')
    else:t(782,395,'Where will the first average land?',22,muted,False,'mm')
    axis(735)
    top=ymax
    step=next(v*10**e for e in range(10) for v in (1,2,5) if v*10**e*5>=top)
    top=((top+step-1)//step)*step
    dy=171/top
    for j in range(0,top+1,step):
        y=735-round(j*dy)
        if j:line(365,y,1200,y,'#d9e5e9',1)
        t(355,y,j,15,muted,False,'rm')

    t(782,539,f'Dashed line at μ = {mu:g}   •   Theoretical standard error = {sd/math.sqrt(size):.3f}',17,muted,True,'mm')
    for k,f in enumerate(freq):
        x=X(centers[k])
        if f:
            d.rectangle((x-half,735-max(1,round(f*dy)),x+half-1,734),fill=teal)
            if dy>=7:
                for j in range(1,f):line(x-half,735-round(j*dy),x+half-1,735-round(j*dy),white,1)
    for y in range(555,735,10):line(X(mu),y,X(mu),y+5,orange,2)
    t(40,613,'Each average adds',19,muted)
    t(40,640,'one count to its bar.',19,muted)
    t(40,693,'Mean of means',17,muted)
    t(288,693,f'{means.mean():.3f}' if n else '—',19,ink,True,'rm')
    t(40,727,'SD of means',17,muted)
    t(288,727,f'{means.std(ddof=1):.3f}' if n>1 else '—',19,ink,True,'rm')
    if len(rows):
        # Stack close observations vertically, retaining the exact horizontal position.
        used=[]
        for i,v in enumerate(vals):
            x=X(v)
            level=0
            while any(abs(x-x0)<19 and j==level for x0,j in used):level+=1
            used.append((x,level))
        gap=min(20,78/max(1,max(j for x,j in used)))
        radius=max(2,min(9,int(gap/2)))
        for i,(x,j) in enumerate(used):
            end=446-j*gap
            a=ease((phase-.12*i/max(1,size-1))/.21)
            b=ease((phase-.46)/.15)
            if phase<.61:
                y0=start(vals[i])
                dot(x*(1-b)+X(m)*b,(y0+(end-y0)*a)*(1-b)+390*b,radius,blue)
            else:dot(x,end,radius,'#6988a0')
        if phase>=.61:
            k=index(m)
            dest=735-(freq[k]+int(moving))*dy
            c=ease((phase-.70)/.30)
            if moving:
                x=X(m)*(1-c)+X(centers[k])*c
                y=390+(dest-390)*c
                rect(x-39,y-18,x+39,y+18,orange,17)
                t(x,y,f'{m:.2f}',17,white,True,'mm')
            else:
                x=X(centers[k])
                line(x-half,dest+1,x+half,dest+1,orange,4)
    return im

import asyncio


def make_frames(B):
    # Small runs show each sample. Large runs skip intermediate frames only.
    for k in range(1,min(B,10 if B<=10 else 1)+1):
        for phase in ([.00,.045,.09,.14,.19,.24,.29,.34,.4,.46,.5,.54,.58,.62,.69,.75,.81,.87,.93,.97,1.] if k==1 else [.05,.18,.26,.35,.43,.54,.65,.78,.90,1.]):
            delay=.075 if k==1 else .045
            if phase in (.4,.69,1.): delay=.55 if k==1 else .16
            yield k,phase,delay
    if B>10:
        for k in np.unique(np.geomspace(2,B,36).round().astype(int)):
            yield int(k),1.,.045

def animation():
    try:
        import ipywidgets as w
    except ImportError:
        print("Use Section 3B in practice.md or contact your instructor.")
        return
    def dropdown(name,options,value,width):
        return w.Dropdown(description=name,options=options,value=value,
                          style={'description_width':'initial'},layout=w.Layout(width=width))
    pop=dropdown('Population',MODELS,QUIZ,'255px')
    size=dropdown('Sample size n',SIZES,2,'185px')
    count=dropdown('Repetitions B',(1,5,10,100,1000,10000),1,'215px')
    def button(label,style=''):
        return w.Button(description=label,button_style=style,layout=w.Layout(width='145px'))
    run=button('Run animation','primary')
    pause=button('Pause')
    pause.disabled=True
    reset=button('Reset')
    reduced=w.Checkbox(description='Skip motion',value=False,indent=False,layout=w.Layout(width='150px'))
    caption=w.HTML()
    chart=w.Image(format='jpeg',layout=w.Layout(width='100%',max_width='1100px'))
    task=None
    paused=False
    def paint(rows,phase=1.,limits=None):
        im=scene(pop.value,rows,phase,limits)
        buffer=BytesIO()
        im.save(buffer,format='JPEG',quality=91,subsampling=0)
        chart.value=buffer.getvalue()
    def lock(busy):
        for control in (pop,size,count,run,reduced):control.disabled=busy
        pause.disabled=not busy or reduced.value
        if not busy:pause.description='Pause'
    def clear(event=None):
        nonlocal task,paused
        if task is not None:task.cancel()
        task=None
        paused=False
        lock(False)
        paint(np.empty((0,size.value)))
        caption.value=f'<b>{pop.value}</b> &nbsp; Samples = {count.value:,} · Observations per sample = {size.value}. Predict where the averages will fall.'
    async def play():
        nonlocal task
        try:
            model,n,B=pop.value,size.value,count.value
            rows=generate(model,n,B)
            frames=[(B,1.,0)] if reduced.value else list(make_frames(B))
            # Keep the same x-axis throughout each run. Include every sample mean.
            visible=np.unique([k-1 for k,_,_ in frames])
            limits=bounds(model,np.r_[rows[visible].ravel(),rows.mean(axis=1)])
            for k,phase,delay in frames:
                while paused:await asyncio.sleep(.08)
                paint(rows[:k],phase,limits)
                action='Drawing observations' if phase<.34 else 'Predict the mean' if phase<.46 else 'Averaging' if phase<.70 else 'Plotting the mean' if phase<1 else 'Mean recorded'
                caption.value=f'<b>Sample {k:,} of {B:,}</b> &nbsp; {action}'
                await asyncio.sleep(delay)
            means=rows.mean(axis=1)
            mu,sd=parameters(model)
            spread=f'{means.std(ddof=1):.3f}' if B>1 else '—'
            caption.value=(f'<b>Sample means = {B:,} · Observations = {n*B:,}.</b> &nbsp; Mean of means = {means.mean():.3f} (theory {mu:g}). '
                           f'Simulated SD of means = {spread} (theory {sd/math.sqrt(n):.3f}).')
            if n<=5:
                values=', '.join(f'{v:.2f}' if model!=QUIZ else str(v) for v in rows[-1])
                caption.value+=f'<br>Last sample ({values}) &nbsp; → &nbsp; mean = {means[-1]:.2f}'
            if B==1:
                caption.value+='<br><small><i>Note. With B = 1, there is only one mean. The sample SD across means requires at least two repetitions.</i></small>'
        except asyncio.CancelledError:
            pass
        except Exception as error:
            caption.value='Animation stopped. '+str(error)
        finally:
            if task is asyncio.current_task():
                task=None
                lock(False)
    def start(event):
        nonlocal task,paused
        if task is not None:return
        paused=False
        lock(True)
        task=asyncio.get_running_loop().create_task(play())
    def toggle(event):
        nonlocal paused
        paused=not paused
        pause.description='Resume' if paused else 'Pause'
    for ctrl in (pop,size,count):ctrl.observe(clear,names='value')
    run.on_click(start)
    pause.on_click(toggle)
    reset.on_click(clear)
    clear()
    def group(*widgets):
        return w.Box(list(widgets),layout=w.Layout(display='flex',flex_flow='row wrap'))
    display(w.VBox([group(pop,size,count),group(run,pause,reset,reduced),caption,chart]))
    return pop,size,count,run,pause,reset,reduced,caption,chart

