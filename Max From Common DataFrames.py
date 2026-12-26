import pandas as pd
import numpy as np
###############################################################################
def max_common(df_a, df_b):
    # Finding the common columns between the two DataFrames
    common_cols = df_a.columns.intersection(df_b.columns)
    # Creating a copy of df_a for the output
    df_out = df_a.copy()
    # For each common column, select the greater value
    for col in common_cols:
        df_out[col] = np.maximum(df_a[col], df_b[col])
    
    return df_out
###############################################################################
def max_common_best(df_a: pd.DataFrame, df_b: pd.DataFrame) -> pd.DataFrame:
    res = df_a.copy()
    common_cols = df_a.columns.intersection(df_b.columns)
    res[common_cols] = df_a[common_cols].clip(lower=df_b[common_cols])
    return res
###############################################################################
df_a = pd.DataFrame([[1, 2], [3, 4]], index=['x', 'y'], columns=['A', 'B'])
df_b = pd.DataFrame([[4, 2], [1, 5]], index=['x', 'y'], columns=['A', 'B'])

print(max_common(df_a, df_b))
print(max_common_best(df_a, df_b))