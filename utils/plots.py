import pandas as pd
import numpy as np
from matplotlib import pyplot as plt
import seaborn as sns
plt.style.use('seaborn-v0_8-poster')
sns.set_style(style="whitegrid")

def stri(
        df,
        cols,
        labels,
        save=False,
        path=None,
        show=True,
        figsize=(12, 10)
    ):

    fig, axes = plt.subplots(nrows=2, ncols=2, figsize=figsize)
    axes = axes.flatten()
    for i, (col, label) in enumerate(zip(cols, labels)):
        sns.stripplot(
            data=df, 
            x="sport_partic_yn_bym1", 
            y=col, 
            ax=axes[i],
            order=[False, True],
            hue="sport_partic_yn_bym1",
            palette={False: 'dimgrey', True: 'slategrey'},
            size=8,
            alpha=0.4,
            legend=False,
            zorder=1
        )
        sns.pointplot(
            data=df, 
            x="sport_partic_yn_bym1", 
            y=col, 
            ax=axes[i],
            order=[False, True],
            estimator=np.median, 
            errorbar=None,
            markers="_", 
            linestyle="none", 
            color="black", 
            markersize=20,
            zorder=2
        )
        axes[i].set_xticklabels(["No", "Yes"])
        axes[i].set_title("")
        axes[i].set_xlabel("Sport Participation")
        axes[i].set_ylabel(label)
        axes[i].grid(False)
    plt.tight_layout()
    if save:
        plt.savefig(path, bbox_inches='tight', dpi=300)
    if show:
        plt.show()
    plt.close()