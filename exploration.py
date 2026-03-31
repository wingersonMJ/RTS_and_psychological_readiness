import pandas as pd
import numpy as np
from utils.cleaning import clean_monthly_data, long_to_wide
from utils.table_1 import table

import seaborn as sns
import matplotlib.pyplot as plt

# load in data 
df = pd.read_csv("../Data/not_clean.csv")
monitoring_length = 1

# convert to wide
df = long_to_wide(
        df,
        month_col_name='month',
        id_col_name='record_id',
        repeated_measure_cols=[
            'monthly_follow_up_timestamp',
            'monthfu_injury_yn',
            'injuries_number',	
            'injury1_timemiss',	
            'injury1_type',	
            'injury1_type_other',	
            'injury1_location',
            'injury1_descrip',
            'injury1_ynsport',	
            'injury1_sport',	
            'injury1ynprovid',	
            'injury1_providtype',	
            'injury1_providtyp_other',	
            'sports_partic_yn',	
            'number_diff_sports',	
            'sport1_type',	
            'sport1_numb_practice',	
            'sport1_hourspract',	
            'sport1_numb_games',	
            'sport1_hours_game',	
            'sport2_type',	
            'sport2_numb_practice',	
            'sport2_hourspract',	
            'sport2_numb_games',	
            'sport2_hours_game',	
            'sport3_type',	
            'sport3_numb_practice',	
            'sport3_hourspract',	
            'sport3_numb_games',	
            'sport3_hours_game',	
            'anx_score',	
            'dep_score'
        ]
)
print(f'Number of subjects: {len(df)}')

# cut down to first 3 months
df = clean_monthly_data(df, monitoring_length)
print(f'Number of subjects: {len(df)}')

# cut to just sport related inj
df = df[df['sports_yn'] == 1]
print(f'Number of subjects: {len(df)}')

# combine to cumulative values
for m in range(1, monitoring_length + 1):
    cum_partic_cols = [f'sports_partic_yn_m{n}' for n in range(1, m + 1)]
    cum_inj_cols = [f'monthfu_injury_yn_m{n}' for n in range(1, m + 1)]
    df[f'sport_partic_yn_bym{m}'] = (df[cum_partic_cols] == 1).max(axis=1)
    df[f'monthfu_injury_yn_bym{m}'] = (df[cum_inj_cols] == 1).max(axis=1)

# summarize participation hours
for m in range(1, monitoring_length + 1):
    practice_num = [f'sport{n}_numb_practice_m{m}' for n in range(1, 4)]
    game_num = [f'sport{n}_numb_games_m{m}' for n in range(1, 4)]
    practice_hrs = [f'sport{n}_hourspract_m{m}' for n in range(1, 4)]
    game_hrs = [f'sport{n}_hours_game_m{m}' for n in range(1, 4)]

    df[f'prac_hrs_total_m{m}'] = sum(
        pd.to_numeric(df[practice_hrs[i]], errors='coerce').fillna(0)
        for i in range(3)
    )
    df[f'gm_hrs_total_m{m}'] = sum(
        pd.to_numeric(df[game_hrs[i]], errors='coerce').fillna(0)
        for i in range(3)
    )
    df[f'prac_num_total_m{m}'] = sum(
        pd.to_numeric(df[practice_num[i]], errors='coerce').fillna(0)
        for i in range(3)
    )
    df[f'gm_num_total_m{m}'] = sum(
        pd.to_numeric(df[game_num[i]], errors='coerce').fillna(0)
        for i in range(3)
    )
    df[f'prac_gm_hrs_total_m{m}'] = df[f'prac_hrs_total_m{m}'] + df[f'gm_hrs_total_m{m}']

# add diff variable
df['sx_rtp_diff'] = (df['doi_to_rtp'] - df['doi_to_sxresolution'])

# save
# df.to_csv("../Data/cleaned.csv")
df = pd.read_csv("../Data/cleaned.csv")
monitoring_length = 1

# participation summaries each month:
for m in range(1, monitoring_length + 1):
    print(f'-- Month {m} --')
    print(f'{df[f'sports_partic_yn_m{m}'].value_counts()}\n')
    temp_df = df[df[f'sports_partic_yn_m{m}'] == 1]
    print(f'{temp_df[f'number_diff_sports_m{m}'].value_counts()}\n')

    print(f'{temp_df[f'prac_hrs_total_m{m}'].describe()}\n')
    print(f'{temp_df[f'gm_hrs_total_m{m}'].describe()}\n')
    print(f'{temp_df[f'prac_gm_hrs_total_m{m}'].describe()}\n')
    print(f'{temp_df[f'prac_num_total_m{m}'].describe()}\n')
    print(f'{temp_df[f'gm_num_total_m{m}'].describe()}\n')

# cumulative summaries across months
for m in range(1, monitoring_length + 1):
    print(f'-- Month {m} --')
    print(f'{df[f'sport_partic_yn_bym{m}'].value_counts()}\n')

# target vars:
binary_targets = [
    'sport_partic_yn_bym1',
]
cont_targets = [
    'prac_gm_hrs_total_m1',
    'sx_rtp_diff',
    'doi_to_rtp',
    'doi_to_sxresolution'
]

# comparison variables
vars = [
    'doi_to_sxresolution',
    'doi_to_rtp',
    'sx_rtp_diff',
    'pcsi_total_current',
    'pcsi_total_current_fu',
    'tsk_total',
    'tsk_total_v2',
    'iprrs_overall_v2',
    'hads_anx_subscale',
    'hads_anx_subscale_v2',
    'hads_depress_subscore',
    'hads_depress_subscore_v2'
]

# groupby summaries and plots
for targ in binary_targets:
    print(f'\n-- {targ} --')
    for var in vars:
        print(f'\n{var}')
        print(df.groupby(targ)[var].mean())

        sns.stripplot(
            data=df,
            x=targ,
            y=var
        )
        plt.show()

for targ in cont_targets:
    temp_df = df[(df[targ] > 0) & (df[targ] < 144)]
    for var in vars:
        plt.scatter(
            x=temp_df[targ],
            y=temp_df[var]
        )
        plt.xlabel(targ)
        plt.ylabel(var)
        plt.show()

# filter high participation values
final_df = df.copy()
final_df.loc[final_df['prac_gm_hrs_total_m1'] > 144, 'prac_gm_hrs_total_m1'] = np.nan
final_df.to_csv("../Data/final_data.csv")
