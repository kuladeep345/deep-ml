import pandas as pd


def clean_products(df, keyword):
    """Split label into a tidy category and name, then keep rows whose name contains keyword."""
    parts = df["label"].str.split(":", n=1, expand=True)
    category = parts[0].str.strip().str.lower()
    name = parts[1].str.replace("_", " ", regex=False).str.strip().str.title()
    result = pd.DataFrame({"sku":df["sku"], "category":category, "name":name})
    result = result[result["name"].str.contains(keyword,case=False, regex=False)].reset_index(drop=True)
    return result
