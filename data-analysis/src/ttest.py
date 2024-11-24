import pandas as pd
import scipy.stats as stats
filepath='./data-processing/data/processed/cardiac_joins.pickle'

def clean_dataframe(filepath='./data-processing/data/processed/cardiac_joins.pickle'):
    '''cleans data frame
    This is ongoing as i run into type issues and spacing'''
    df=pd.read_pickle(filepath) 
    df.columns = df.columns.str.replace(r'["\']', '', regex=True) #columns had lots of characters 
    df=df.drop(df[df['Urbanicity'].str.strip() == ''].index) #doesn't come up as NA just as a bunch of spaces
    df['Urbanicity']=df['Urbanicity'].str.strip()
    df['ageinyear']=df['ageinyear'].astype(int)
    df['EMSSystemResponseTimeMin']=df['EMSSystemResponseTimeMin'].str.replace('. ', '')
    df=df.drop(df[df['EMSSystemResponseTimeMin'].str.strip() == ''].index)
    df['EMSSystemResponseTimeMin']=df['EMSSystemResponseTimeMin'].astype(float)
    return df


def by_urbanicity(df):
    '''Splits them for analysis - 
    probably not necessary but EP playing with data will fix in future'''
    df=clean_dataframe(filepath)
    dfurban=df[df['Urbanicity'].isin(['Urban','Suburban'])]
    dfrural= df[df['Urbanicity'] == 'Rural']
    return dfurban, dfrural

def tscores():
    '''Article used 2 sample T testing for Age in Years,
      & Response time in minutes'''
    df=clean_dataframe()
    dfurban, dfrural=by_urbanicity(df)  #these will probably go in a main function at some point
    p_valueAge = stats.ttest_ind(dfurban['ageinyear'], dfrural['ageinyear'])[1] #don't need tstat 
    p_valueMinutes = stats.ttest_ind(dfurban['EMSSystemResponseTimeMin'], dfrural['EMSSystemResponseTimeMin'])[1]
    print(f'Average Age for Urban Areas {dfurban['ageinyear'].mean():.2f}\nAverage Age for Rural Areas {dfrural['ageinyear'].mean():.2f}')
    print(f'Age In Year P Score {p_valueAge:.3f}')
    print(f'Average Time of response for Urban Areas {dfurban['EMSSystemResponseTimeMin'].mean():.2f} minutes\nAverage Age for Rural Areas {dfrural['EMSSystemResponseTimeMin'].mean():.2f} minutes')
    print(f'Age In Year P Score {p_valueMinutes:.3f}')

def chisquaretest():
    '''used chi square for all other variables'''
    pass




