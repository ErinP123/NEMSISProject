import pandas as pd
import scipy.stats as stats

def clean_dataframe(filepath='data-processing/data/processed/erin_trial2.pickle'):
    '''cleans data frame
    This is ongoing as i run into type issues and spacing'''
    df=pd.read_pickle(filepath) 
    df.columns = df.columns.str.replace(r'["\']', '', regex=True) #columns had lots of characters 
    df=df.drop(df[df['Urbanicity'].str.strip() == ''].index) #doesn't come up as NA just as a bunch of spaces
    df['Urbanicity']=df['Urbanicity'].str.strip()
    df['ageinyear']=df['ageinyear'].astype(int)
    df['EMSSystemResponseTimeMin']=df['EMSSystemResponseTimeMin'].str.replace('. ', '')
    df=df.drop(df[df['EMSSystemResponseTimeMin'].str.strip() == ''].index)
    df['EMSSystemResponseTimeMin']=df['EMSSystemResponseTimeMin'].astype(float) #everythin is an OBJECT
    
    columns=['eArrest_01', 'eArrest_02', 'eArrest_05', 'eArrest_11', 'eArrest_16',
       'eArrest_18', 'eDisposition_12', 'eDisposition_19', 'eOutcome_01',
       'eOutcome_02', 'ePatient_13', 'eResponse_15', 'eScene_08', 'eScene_09',
       'eSituation_02', 'eSituation_13', 'eArrest_03', 'eArrest_04',
       'eArrest_09', 'eArrest_12', 'eMedications_03', 'eMedications_05', 'eMedications_06', 'eProcedures_03',
       'eVitals_06', 'eArrest_17', 'eMedications_07'] #list of columns with trailing spaces

    for col in columns: 
        df[col]=df[col].str.replace(r'\s+', '', regex=True).str.strip() #strip the spaces
    
    df['eMedications_05']=df['eMedications_05'].astype(float) #makes float for use in later analysis
    
    df['Urbanicity'] = df['Urbanicity'].apply(
        lambda place: 'Urban' if place in ['Urban', 'Suburban']
        else 'Rural' if place in ['Rural', 'Wilderness'] 
        else None)
    #df.to_pickle('./data-processing/data/processed/cleaned.pkl')
    return df

def by_urbanicity(filepath):
    '''Splits them for analysis - 
    probably not necessary but EP playing with data will fix in future'''
    df=clean_dataframe(filepath)
    dfurban=df[df['Urbanicity'].isin(['Urban','Suburban'])]
    dfrural= df[df['Urbanicity'].isin(['Rural','Wilderness'])]
    return dfurban, dfrural 
##NOt sure if we need this - Revisit 2 sided 

def tscores(dfurban, dfrural):
    '''Article used 2 sample T testing (This is different then the other tests) 
        for Age in Years,
      & Response time in minutes'''
    p_valueAge = stats.ttest_ind(dfurban['ageinyear'], dfrural['ageinyear'])[1] #don't need tstat 
    p_valueMinutes = stats.ttest_ind(dfurban['EMSSystemResponseTimeMin'], dfrural['EMSSystemResponseTimeMin'])[1]
    print(f'Average Age for Urban Areas {dfurban['ageinyear'].mean():.2f}\nAverage Age for Rural Areas {dfrural['ageinyear'].mean():.2f}')
    print(f'Age In Year P Score {p_valueAge:.4f}\n')
    print(f'\nAverage Time of response for Urban Areas {dfurban['EMSSystemResponseTimeMin'].mean():.2f} minutes\nAverage Age for Rural Areas {dfrural['EMSSystemResponseTimeMin'].mean():.2f} minutes')
    print(f'Time in min P Score {p_valueMinutes:.4f}')
#DOES THIS LIVE IN SPECIAL EPI ANALYSIS NOW? 
# def epinephrineusage(df): #add df in here
#     '''used chi square for epinephrine use
#     used eMedications_03 and codes
#     317361,328316,330545,727345,727316'''
#     df = df.drop(df[df['eMedications_03'].isin(["7701001", "7701003"])].index) #drops no knowledge
#     contingency_table = pd.crosstab(df['eMedications_03'].isin(['317361', '328316', '330545', '727345', '727316', '314610', '1375913', '3992', '214545', '1010751', '1010759', '727386', '727347', '452470', '328314']),
#     df['Urbanicity'])   
#     percent = pd.crosstab(df['eMedications_03'].isin(['317361', '328316', '330545', '727345', '727316', '314610', '1375913', '3992', '214545', '1010751', '1010759', '727386', '727347', '452470', '328314']),
#     df['Urbanicity'], normalize='columns')*100 
#     chi2, p, dof, expected = stats.chi2_contingency(contingency_table)
#     print("\nChi-Square Test Results for Epinephrine Usage:")
#     print('\nContingency Table(raw numbers):')
#     print(contingency_table)
#     print('\nContingency Table(Percents):')
#     print(percent.round(2))

#     print(f"\nChi-Square Stat : {chi2:.2f}")
#     print(f"p-score: {p:.4f}")


def cpr_prior(df):
    '''Works with CPR Prior to ems getting there (eArrest_05)
    this has 4 codes - do we want to work with all 4 or scrub the 2? '''
    df = df.drop(df[df['eArrest_05'].isin(["7701001", "7701003"])].index) #drops no knowledge 

    
    contingency_table = pd.crosstab(df['eArrest_05'] == '9923003', df['Urbanicity'])
    percent=pd.crosstab(df['eArrest_05'] == '9923003', df['Urbanicity'], normalize='columns')*100
    chi2, p, dof, expected = stats.chi2_contingency(contingency_table)
    print("\nChi-Square Test Results for CPR Prior to EMS Arrival:")
    print('\nContingency Table(raw numbers):')
    print(contingency_table)
    print('\nContingency Table(Percents):')
    print(percent.round(2))

    print(f"\nChi-Square Stat : {chi2:.2f}")
    print(f"p-score : {p:.4f}")

def gender_differences(df):
    '''Differences in gender (epatient_13)
    Only using code 9906003 which is Assigned male at birth-
    can expand to include trandgender folx'''
    
    contingency_table = pd.crosstab(df['ePatient_13'] == '9906003', df['Urbanicity'])
    percent = pd.crosstab(df['ePatient_13'] == '9906003', df['Urbanicity'], normalize='columns')*100

    chi2, p, dof, expected = stats.chi2_contingency(contingency_table)
    print('\nChi-Square Test Results for Males:')
    print('\nContingency Table(raw numbers):')
    print(contingency_table)
    print('\nContingency Table(Percents):')
    print(percent.round(2))

    print(f"\nChi-Square Stat: {chi2:.4f}")
    print(f"p-score : {p:.4f}")
    

# def setting(df):
#     '''is this a public setting'''
    
#     contingency_table = pd.crosstab(df['eScene_09'] == ''#WHATCODEGOESHERE, df['Urbanicity'], normalize='index')
#     chi2, p, dof, expected = stats.chi2_contingency(contingency_table)
#     print("\nChi-Square Test Results for Males:")
#     print("\nContingency Table:")
#     print(contingency_table)

#     print(f"\nChi-Square Stat: {chi2:.4f}")
#     print(f"p-score : {p:.4f}")

def roscchi(df):
    '''Used Chi square to determine differencein ROSC using 
    column eArrest_12 and codes 3012003, 3012005, 3012007'''
    contingency_table = pd.crosstab(df['eArrest_12'].isin(['3012003','3012005','3012007']),df['Urbanicity'])
    percent = pd.crosstab(df['eArrest_12'].isin(['3012003','3012005','3012007']),df['Urbanicity'], normalize='columns')*100

   
    chi2, p, dof, expected = stats.chi2_contingency(contingency_table)
    print("\nChi-Square Test Results For Having Achieved ROSC:")
    print('\nContingency Table(raw numbers):')
    print(contingency_table)
    print('\nContingency Table(Percents):')
    print(percent.round(2))

    print(f"\nChi-Square Stat : {chi2:.4f}")
    print(f"p-score: {p:.4f}")

def main():
    filepath='data-processing/data/processed/erin_trial2.pickle'
    dfurban, dfrural= by_urbanicity(filepath)
    df=clean_dataframe(filepath)
    tscores(dfurban, dfrural)
    #epinephrineusage(df)
    cpr_prior(df)
    gender_differences(df)
    roscchi(df)

if __name__ == "__main__":
    main()