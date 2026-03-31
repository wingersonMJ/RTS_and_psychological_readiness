import pandas as pd
import numpy as np
from scipy import stats
import matplotlib.pyplot as plt
import seaborn as sns
import statsmodels.api as sm

from utils.table_1 import table
from utils.hypoth_testing import binary_comps, correlations
from utils.linear_regress_assumptions import check_assumptions
from utils.plots import stri

df = pd.read_csv("../Data/final_data.csv")

# primary vars
partic = 'sport_partic_yn_bym1'
hours = 'prac_gm_hrs_total_m1'
print((df[hours] == 0).sum())
df[hours] = df[hours].replace(0, np.nan)
print((df[hours] == 0).sum())

non_zero_hours = df[df[partic] == 1]
non_zero_hours[hours].min()
non_zero_hours[hours].max()
non_zero_hours[hours].mean()
non_zero_hours[hours].std()

#### Descriptive statistics
table(
    df,
    cont=['age_visit', 'height', 'weight', 'doi_to_v1', 'prac_gm_hrs_total_m1'],
    cat=['fivep_sex', 'race___0', 'race___1', 'race___2', 
         'race___3', 'race___4', 'race___6', 'ethnicity'],
    gb=partic,
    pval=False
)
# inj
table(
    df,
    cont=[],
    cat=['sports_yn', 'physactivity_yn', 'conc_hx_yn', 
         'mskinjury_hx_yn'],
    gb=partic
)
# main vars
table(
    df,
    cont=[
    'doi_to_sxresolution', 'doi_to_rtp', 'sx_rtp_diff',
    'pcsi_total_current', 'pcsi_total_current_fu', 'pcsi_total_current_v3',
    'tsk_total', 'tsk_total_v2', 'tsk_total_v3',
    'iprrs_overall_v2', 'iprrs_overall_v3',
    'hads_anx_subscale', 'hads_anx_subscale_v2', 'hads_anx_subscale_v3'
    ],
    cat=[],
    gb=partic
)
# timeline vars
table(
    df,
    cont=[
        'doi_to_v1', 'v1_to_v2', 'v2_to_v3',
    ],
    cat=[],
    gb=partic
)

# fix biological sex
df['fivep_sex'].replace(2, 1, inplace=True)

### Describe sports participated in
for col in ['sport1_type_m1', 'sport2_type_m1', 'sport3_type_m1']:
    print(df[col].value_counts())

### Binary comparisons: PARTIC
binary_comps(
        df,
        cats=[
            'fivep_sex', 'race___0', 'race___1', 'race___2',
            'race___3', 'race___4', 'race___6'
        ],
        conts=[
            'age_visit', 'height', 'weight', 'doi_to_v1'
        ],
        binary_separator=partic
)

binary_comps(
    df,
    cats=[
    'physactivity_yn', 'conc_hx_yn', 'mskinjury_hx_yn'
    ],
    conts=None,
    binary_separator=partic
)

binary_comps(
    df, 
    cats=None,
    conts=[
            'doi_to_sxresolution', 'doi_to_rtp',
            'pcsi_total_current', 'pcsi_total_current_fu', 
            'pcsi_total_current_v3',
            'tsk_total', 'tsk_total_v2', 'tsk_total_v3',
            'iprrs_score_v2', 'iprrs_score_v3',
            'hads_anx_subscale', 'hads_anx_subscale_v2', 
            'hads_anx_subscale_v3'
    ],
    binary_separator=partic
)

### Figure 1: Stripplots
stri(
    df,
    cols=[
        'iprrs_score_v2', 'iprrs_score_v3',
        'tsk_total_v2', 'tsk_total_v3'
    ],
    labels=[
        'IPRRS (sx resolution)', 'IPRRS (follow-up)',
        'TSK (sx resolution)', 'TSK (follow-up)'
    ],
    save=True,
    path="./figs/Figure_1.jpg",
    show=True,
    figsize=(12, 8)
    )

### test normality for hours variable
temp_df = df[df[hours].notna()]
res = stats.normaltest(temp_df[hours])
print(res.statistic)
print(res.pvalue)

### check hours values
plt.figure()
plt.hist(temp_df[hours])
plt.show()

### Continous comparisons: HOURS
correlations(
        df, 
        cats=[
        'fivep_sex', 'race___0', 'race___1', 'race___2', 'race___3', 
        'race___4', 'race___6'
        ], 
        conts=[
        'age_visit', 'height', 'weight'
        ],
        target=hours
)
# inj
correlations(
        df, 
        cats=[
        'sports_yn', 'physactivity_yn', 'conc_hx_yn', 'mskinjury_hx_yn'
        ], 
        conts=None,
        target=hours
)
# vars
correlations(
        df, 
        cats=None, 
        conts=[
        'doi_to_sxresolution', 'doi_to_rtp',
        'pcsi_total_current', 'pcsi_total_current_fu', 'pcsi_total_current_v3',
        'tsk_total', 'tsk_total_v2', 'tsk_total_v3',
        'iprrs_score_v2', 'iprrs_score_v3',
        'hads_anx_subscale', 'hads_anx_subscale_v2', 'hads_anx_subscale_v3'
        ],
        target=hours
)

### correlation table for table 2:
correlations(
        df, 
        cats=None, 
        conts=[
        'tsk_total_v2', 'tsk_total_v3',
        'iprrs_score_v2', 'iprrs_score_v3',
        ],
        target='tsk_total_v2'
)
correlations(
        df, 
        cats=None, 
        conts=[
        'tsk_total_v2', 'tsk_total_v3',
        'iprrs_score_v2', 'iprrs_score_v3',
        ],
        target='tsk_total_v3'
)
correlations(
        df, 
        cats=None, 
        conts=[
        'tsk_total_v2', 'tsk_total_v3',
        'iprrs_score_v2', 'iprrs_score_v3',
        ],
        target='iprrs_score_v3'
)

### correlation plots
plot_df = df[[
    'iprrs_score_v2', 'iprrs_score_v3',
    'tsk_total_v2', 'tsk_total_v3', 'prac_gm_hrs_total_m1'
]]
sns.pairplot(plot_df)
plt.show()


### Predicting IPRRS v3
# predicting iprrs v3 - partic
df['sport_partic_yn_bym1'] = df['sport_partic_yn_bym1'].astype(int)
cols = ['doi_to_sxresolution', 'sport_partic_yn_bym1', 'iprrs_score_v3', 'iprrs_score_v2']
temp = df[cols].dropna()
X = temp[['doi_to_sxresolution', 'sport_partic_yn_bym1', 'iprrs_score_v2']]
X = sm.add_constant(X)
y = temp['iprrs_score_v3']
model = sm.OLS(y, X).fit()
print(model.summary())
check_assumptions(model, X, y)

# predicting iprrs v3 - hours
cols = ['doi_to_sxresolution', 'prac_gm_hrs_total_m1', 'iprrs_score_v3', 'iprrs_score_v2']
temp = df[cols].dropna()
X = temp[['doi_to_sxresolution', 'prac_gm_hrs_total_m1', 'iprrs_score_v2']]
X = sm.add_constant(X)
y = temp['iprrs_score_v3']
model = sm.OLS(y, X).fit()
print(model.summary())
check_assumptions(model, X, y)

### Predicting TSK v3
# predicting tsk v3 - partic
cols = ['doi_to_sxresolution', 'sport_partic_yn_bym1', 'tsk_total_v3', 'tsk_total_v2']
temp = df[cols].dropna()
X = temp[['doi_to_sxresolution', 'sport_partic_yn_bym1', 'tsk_total_v2']]
X = sm.add_constant(X)
y = temp['tsk_total_v3']
model = sm.OLS(y, X).fit()
print(model.summary())
check_assumptions(model, X, y)

# predicting tsk v3 - hours
cols = ['doi_to_sxresolution', 'prac_gm_hrs_total_m1', 'tsk_total_v3', 'tsk_total_v2']
temp = df[cols].dropna()
X = temp[['doi_to_sxresolution', 'prac_gm_hrs_total_m1', 'tsk_total_v2']]
X = sm.add_constant(X)
y = temp['tsk_total_v3']
model = sm.OLS(y, X).fit()
print(model.summary())
check_assumptions(model, X, y)


### Exploratory extra interaction model
# predicting iprrs v3 - hours
cols = ['doi_to_sxresolution', 'prac_gm_hrs_total_m1', 'iprrs_score_v3', 'iprrs_score_v2']
temp = df[cols].dropna()
X = temp[['doi_to_sxresolution', 'prac_gm_hrs_total_m1', 'iprrs_score_v2']]
X['iprrs_v2_X_hours'] = (X['prac_gm_hrs_total_m1'] * X['iprrs_score_v2'])
X = sm.add_constant(X)
y = temp['iprrs_score_v3']
model = sm.OLS(y, X).fit()
print(model.summary())
check_assumptions(model, X, y)
