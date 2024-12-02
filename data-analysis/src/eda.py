import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def eda_graph(df):
    '''Graph split up by CPR Care based on living situation'''
    df=df.dropna(subset=['Urbanicity', 'End_of_EMS_Cardiac_Arrest_Event']).copy()
    g=sns.countplot(df, x='Urbanicity', hue='CPR_Care_Provided_Prior_to_EMS_Arrival')
    g.set_xticklabels(['Rural','Urban','Suburban','Wilderness'])
    plt.title('Urbanization level and CPR Care')
    plt.xlabel('Housing Environment')
    plt.ylabel('Count')
    plt.show()

def main():
    df=pd.read_pickle('data-analysis/data/events_renamed.pickle')
    eda_graph(df)

if __name__ == "__main__":
    main()