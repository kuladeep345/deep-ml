import pandas as pd


def select_orders(df, countries, low, high):
    """Return order_id, country, amount for the orders that pass the rule."""
    df = df[df['country'].isin(countries)]
    df = df[((df['amount']<=high) & (df['amount']>=low)|df['vip'])]
    df =df[['order_id', 'country', 'amount']]
    return df
