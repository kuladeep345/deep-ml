import pandas as pd


def first_look(df):
    """Return (shape, summary) where summary has one row per column of df."""
    summary_dict = {'column':[],'dtype':[], 'missing':[], 'unique':[]}
    for col in df.columns:
        summary_dict['column'].append(col)
        summary_dict['dtype'].append(df[col].dtype.name)
        summary_dict['missing'].append(df[col].isna().sum())
        summary_dict['unique'].append(df[col].nunique())
    
    return df.shape, pd.DataFrame(summary_dict)
