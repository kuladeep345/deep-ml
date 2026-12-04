import pandas as pd

def solution(df):
    drop_columns = df.columns[df.isna().mean()>0.5].to_list()
    df = df.drop(columns = drop_columns)
    df = df[df.isna().mean(axis=1)<=0.5]
    num_cols = df.select_dtypes(include="number").columns.to_list()
    obj_cols = df.select_dtypes(include =["object", "string", "category"]).columns.to_list()
    if num_cols:
        df[num_cols] = df[num_cols].fillna(df[num_cols].mean())
    if obj_cols:
        df[obj_cols] = df[obj_cols].fillna(df[obj_cols].mode().iloc[0])
    return df