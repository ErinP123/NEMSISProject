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
\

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

def cpr_prior(df):
    '''Works with CPR Prior to ems getting there (eArrest_05)
    this has 4 codes - do we want to work with all 4 or scrub the 2? '''
    df = df.drop(df[df['eArrest_05'].isin(["7701001", "7701003"])].index) #drops no knowledge 

    
    contingency_table = pd.crosstab(df['eArrest_05'] == '9923003', df['Urbanicity'],margins=True)
    percent=pd.crosstab(df['eArrest_05'] == '9923003', df['Urbanicity'], normalize='columns',margins=True)*100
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
    df = df.drop(df[df['ePatient_13'].isin(["7701001", "7701003", '9906005'])].index) #drops no knowledge 

    contingency_table = pd.crosstab(df['ePatient_13'] == '9906003', df['Urbanicity'],margins=True)
    percent = pd.crosstab(df['ePatient_13'] == '9906003', df['Urbanicity'], normalize='columns',margins=True)*100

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

    df = df.drop(df[df['eArrest_12'].isin(["7701001", "7701003"])].index) #drops no knowledge 

    contingency_table = pd.crosstab(df['eArrest_12'].isin(['3012003','3012005','3012007']),df['Urbanicity'],margins=True)
    percent = pd.crosstab(df['eArrest_12'].isin(['3012003','3012005','3012007']),df['Urbanicity'], normalize='columns', margins=True)*100

   
    chi2, p, dof, expected = stats.chi2_contingency(contingency_table)
    print("\nChi-Square Test Results For Having Achieved ROSC:")
    print('\nContingency Table(raw numbers):')
    print(contingency_table)
    print('\nContingency Table(Percents):')
    print(percent.round(2))

    print(f"\nChi-Square Stat : {chi2:.4f}")
    print(f"p-score: {p:.4f}")

def shockable_rhythm(df):

    ''''Did the patient have shockable rhythm? eArrest_11'''

    contingency_table = pd.crosstab(df['eArrest_11'].isin(['3011009','3011011','3011013']),df['Urbanicity'],margins=True)
    percent = pd.crosstab(df['eArrest_11'].isin(['3011009','3011011','3011013']),df['Urbanicity'], normalize='columns',margins=True)*100

   
    chi2, p, dof, expected = stats.chi2_contingency(contingency_table)
    print("\nChi-Square Test Results For Having Shockable Rhythm:")
    print('\nContingency Table(raw numbers):')
    print(contingency_table)
    print('\nContingency Table(Percents):')
    print(percent.round(2))

    print(f"\nChi-Square Stat : {chi2:.4f}")
    print(f"p-score: {p:.4f}")

def mechanicalCPR(df):
    ''''Did the patient have mechanicalCPR? eArrest_09'''
    df = df.drop(df[df['eArrest_09'].isin(["7701001", "7701003"])].index) #drops no knowledge 

    contingency_table = pd.crosstab(df['eArrest_09'].isin(['3009003','3009005','3009007','3009015']),df['Urbanicity'],margins=True)
    percent = pd.crosstab(df['eArrest_09'].isin(['3009003','3009005','3009007','3009015']),df['Urbanicity'], normalize='columns',margins=True)*100

   
    chi2, p, dof, expected = stats.chi2_contingency(contingency_table)
    print("\nChi-Square Test Results For Having Mechanical CPR:")
    print('\nContingency Table(raw numbers):')
    print(contingency_table)
    print('\nContingency Table(Percents):')
    print(percent.round(2))

    print(f"\nChi-Square Stat : {chi2:.4f}")
    print(f"p-score: {p:.4f}")

def ArrestWitnessed(df):
    ''''Did EMS see the Arrest (eArrest_04)'''
    df = df.drop(df[df['eArrest_04'].isin(["7701001", "7701003"])].index) #drops no knowledge 

    contingency_table = pd.crosstab(df['eArrest_04'].isin(['3004005']),df['Urbanicity'],margins=True)
    percent = pd.crosstab(df['eArrest_04'].isin(['3004005']),df['Urbanicity'], normalize='columns',margins=True)*100

   
    chi2, p, dof, expected = stats.chi2_contingency(contingency_table)
    print("\nChi-Square Test Results For Having been witnessed by a medical provider:")
    print('\nContingency Table(raw numbers):')
    print(contingency_table)
    print('\nContingency Table(Percents):')
    print(percent.round(2))

    print(f"\nChi-Square Stat : {chi2:.4f}")
    print(f"p-score: {p:.4f}")

def ALS_care(df):
    ''''Did EMS see the Arrest (eResponse_15)'''
    df = df.drop(df[df['eResponse_15'].isin(["7701001", "7701003"])].index) #drops no knowledge 

    contingency_table = pd.crosstab(df['eResponse_15'].isin(['2215009','2215011','2215013','2215015','2215017','2215019']),df['Urbanicity'],margins=True)
    percent = pd.crosstab(df['eResponse_15'].isin(['2215009','2215011','2215013','2215015','2215017','2215019']),df['Urbanicity'], normalize='columns',margins=True)*100

   
    chi2, p, dof, expected = stats.chi2_contingency(contingency_table)
    print("\nChi-Square Test Results For Advanced Life Support:")
    print('\nContingency Table(raw numbers):')
    print(contingency_table)
    print('\nContingency Table(Percents):')
    print(percent.round(2))

    print(f"\nChi-Square Stat : {chi2:.4f}")
    print(f"p-score: {p:.4f}")

#This needs to be rethought
def patient_transport(df):
    ''''Did Patient get Transported? (eDisposition_12)
    From paper author - Only activations where patient was treated and 
    transported by this EMS unit or dead at scene with resuscitation attempted were included.'''
    df = df.drop(df[df['eDisposition_12'].isin(["7701001", "7701003"])].index) #drops no knowledge 

    contingency_table = pd.crosstab(df['eDisposition_12'].isin(['4212017','4212033']),df['Urbanicity'],margins=True)
    percent = pd.crosstab(df['eDisposition_12'].isin(['4212017','4212033']),df['Urbanicity'], normalize='columns',margins=True)*100

   
    chi2, p, dof, expected = stats.chi2_contingency(contingency_table)
    print("\nChi-Square Test Results For Patient Transported:")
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
    cpr_prior(df)
    gender_differences(df)
    roscchi(df)
    shockable_rhythm(df)
    mechanicalCPR(df)
    ArrestWitnessed(df)
    ALS_care(df)
    #patient_transport(df)

if __name__ == "__main__":
    main()