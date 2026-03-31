import numpy as np
from scipy import stats
import matplotlib.pyplot as plt

def check_assumptions(
        model, 
        X, 
        y
):
    fitted = model.fittedvalues
    residuals = model.resid

    fig, axes = plt.subplots(1, 3, figsize=(12, 4))

    axes[0].scatter(fitted, residuals, alpha=0.4)
    axes[0].axhline(0, color='red', linestyle='--')
    axes[0].set(title='Residuals vs Fitted', xlabel='Fitted', ylabel='Residuals')

    stats.probplot(residuals, plot=axes[1])
    axes[1].set_title('Q-Q Plot')

    axes[2].scatter(fitted, np.sqrt(np.abs(residuals)), alpha=0.4)
    axes[2].set(title='Scale-Location', xlabel='Fitted', ylabel='√|Residuals|')

    plt.tight_layout()
    plt.show()

    _, p = stats.shapiro(residuals)
    print(f"Shapiro-Wilk p-value: {p:.4f} ({'normal' if p > 0.05 else 'non-normal'})")
