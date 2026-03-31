import pandas as pd
import numpy as np
from scipy import stats
from scipy.stats.contingency import crosstab

def binary_comps(
        df,
        cats=None,
        conts=None,
        binary_separator=None
):
    cats = cats or []
    conts = conts or []

    # categorical variables
    for cat in cats:
        temp_df = df[df[cat].notna()]
        tru = temp_df.loc[temp_df[binary_separator] == 1, cat]
        fal = temp_df.loc[temp_df[binary_separator] == 0, cat]

        print(f"\n{cat}")
        cross = crosstab(temp_df[cat], temp_df[binary_separator])
        conteng = cross.count

        if (conteng < 5).any():
            try:
                print("Fisher's Exact:")
                fish = stats.fisher_exact(
                    conteng, alternative='two-sided'
                )
                p = fish.pvalue
            except: 
                print("Could not run Fisher's Exact test")
                p = None
        else:
            try:
                print("Chi2 Test:")
                chi = stats.chi2_contingency(conteng)
                p = chi.pvalue
            except:
                print("Could not run Chi2 test")
                p = None
        

        print(pd.DataFrame(
            cross.count, index=cross.elements[0], columns=cross.elements[1])
        )
        print(f"P-Value: {p}")

    # continous variables
    for cont in conts:
        temp_df = df[df[cont].notna()]
        tru = temp_df.loc[temp_df[binary_separator] == 1, cont]
        fal = temp_df.loc[temp_df[binary_separator] == 0, cont]

        print(f"\n{cont}")
        norm = stats.normaltest(temp_df[cont])
        print(f"Normality: {norm.statistic:.2f}")
        print(f"P-value: {norm.pvalue:.4f}")

        if norm.pvalue < 0.05:
            try:
                print("Mann Whitney U:")
                res = stats.mannwhitneyu(
                    tru, fal, method='exact'
                )
                s, p = res.statistic, res.pvalue
            except:
                print("Could not run MannU test")
                s, p = None, None
        else:
            try:
                print("Independent t-test:")
                res = stats.ttest_ind(
                    tru, fal, equal_var=True
                )
                s, p = res.statistic, res.pvalue
            except:
                print("Could not run T-test")
                s, p = None, None
        
        print(
            f"Y - Mean (sd): {np.mean(tru):.1f} ({np.std(tru):.2f})",
            f"N - Mean (sd): {np.mean(fal):.1f} ({np.std(fal):.2f})",
            f"Statistic: {s:.2f}     P-Value: {p:.4f}"
        )

def correlations(
        df, 
        cats=None, 
        conts=None,
        target=None
):
    cats = cats or []
    conts = conts or []

    # categoricals
    for cat in cats:
        temp_df = df[df[cat].notna()]
        temp_df = temp_df[temp_df[target].notna()]
        g1 = temp_df.loc[temp_df[cat] == 1, target]
        g2 = temp_df.loc[temp_df[cat] == 0, target]

        print(f"\n{cat}")
        try:
            print("Mann Whitney U:")
            res = stats.mannwhitneyu(
                g1, g2, method='exact'
            )
            s, p = res.statistic, res.pvalue
            print(
                f"1 - Mean (sd): {np.mean(g1):.1f} ({np.std(g1):.2f})",
                f"0 - Mean (sd): {np.mean(g2):.1f} ({np.std(g2):.2f})",
                f"Statistic: {s:.2f}     P-Value: {p:.4f}"
            )
        except:
            print("Could not run MannU test")

    # continuous
    for cont in conts:
        temp_df = df[df[cont].notna()]
        temp_df = temp_df[temp_df[target].notna()]

        print(f"\n{cont}")
        try:
            print("Spearman Rho:")
            s, p = stats.spearmanr(temp_df[cont], temp_df[target])
            print(
                f"Statistic: {s:.2f}     P-Value: {p:.4f}"
            )
        except:
            print("Could not run Spearman test")
