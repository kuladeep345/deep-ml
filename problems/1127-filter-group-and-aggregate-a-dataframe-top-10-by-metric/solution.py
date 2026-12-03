import pandas as pd

def solution(df):
    df= df[df["status"]=="completed"]
    df = df.groupby("region")["amount"].sum().reset_index()
    df = df.sort_values(by=["amount"],ascending=False).head(10)
    return df