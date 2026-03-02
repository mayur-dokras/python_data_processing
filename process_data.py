import pandas as pd

df = pd.read_csv("sample_data.csv")

df = df.dropna(subset=["key_column"])
df["date_column"] = pd.to_datetime(df["date_column"], errors="coerce")

df["value_column"] = pd.to_numeric(df["value_column"], errors="coerce").fillna(0)
df["value"] = pd.to_numeric(df["value"], errors="coerce").fillna(0)

df["new_column"] = df["value_column"].apply(lambda x: x * 2)

df = df.dropna(subset=["date_column"])

summary = df.groupby("category").agg({"value": ["sum", "mean", "count"]})

print(summary)
print(f"\nProcessed = {len(df)} valid rows.")
