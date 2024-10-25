import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_pickle('events_renamed.pickle')
print(df.shape)
print(df.head())
print(df.columns)
df=df.dropna(subset=['ageinyear', 'End_of_EMS_Cardiac_Arrest_Event']).copy()
plt.plot(df, df['ageinyear'], df['End_of_EMS_Cardiac_Arrest_Event'])
plt.show()