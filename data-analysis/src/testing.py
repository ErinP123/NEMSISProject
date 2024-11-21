import pandas as pd

df2 = pd.read_pickle('./data-processing/data/processed/events.pickle')
print(df2.columns)
print(df2.shape)
