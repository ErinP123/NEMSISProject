import pandas as pd

df = pd.read_pickle('data-processing/data/processed/cardiac_joins.pickle')
print(df.shape)
print(df.columns)
print(df.head(25))