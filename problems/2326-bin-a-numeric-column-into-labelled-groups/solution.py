import pandas as pd


def count_by_band(df, edges, labels):
    """Return one row per band with the number of ages in [lower edge, upper edge)."""
    bands = pd.cut(df["age"], bins=edges,labels=labels, right=False)
    counts = bands.value_counts(sort=False).reindex(labels, fill_value=0)
    return pd.DataFrame({"band":labels,
                        "count": counts.tolist()})
