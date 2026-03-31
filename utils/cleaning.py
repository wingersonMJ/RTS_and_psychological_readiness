import pandas as pd
import numpy as np

def long_to_wide(
        df,
        month_col_name,
        id_col_name,
        repeated_measure_cols
):
        repeated = df[df[month_col_name]>0]
        static = df[df[month_col_name]==0]

        wide = repeated.pivot(
                        index=id_col_name, 
                        columns=month_col_name,
                        values=repeated_measure_cols)

        wide.columns = [f'{col}_m{int(month)}' for col, month in wide.columns]
        wide = wide.reset_index()

        static = static.drop_duplicates(subset=id_col_name).drop(columns=[month_col_name])
        static = static.drop(columns=repeated_measure_cols, errors='ignore')

        final_df = wide.merge(static, on=id_col_name, how='outer')

        return final_df


def clean_monthly_data(
        df,
        number_of_months         
):
        # cut down to just number of months
        months_to_exclude = np.arange(number_of_months + 1, 13)
        suffixes = {f'_m{month}' for month in months_to_exclude}

        cols_to_drop = []
        for col in df.columns:
                if any(col.endswith(s) for s in suffixes):
                        cols_to_drop.append(col)

        df = df.drop(columns=cols_to_drop)

        # add binary column
        cols_to_sum = []
        for col in df.columns:
               if col.startswith('monthfu_injury_yn_'):
                      cols_to_sum.append(col)
        df[f'inj_by_month_{number_of_months}'] = df[cols_to_sum].eq(1).any(axis=1).astype(int)
        df[f'inj_months_assessed_{number_of_months}'] = df[cols_to_sum].notna().sum(axis=1)

        # drop row if number of completed surveys is < 1/3 of total surveys
        threshold = number_of_months / 3
        df = df[df[f'inj_months_assessed_{number_of_months}'] >= threshold]

        return df
