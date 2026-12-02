import pandas as pd


def top_products_per_store(df, n):
    """Return each store's n best-selling products, sorted as described."""
    df = df.sort_values(by=['store', 'units','product'], ascending=[True, False, True])
    df = df.groupby('store').head(n)
    return df
