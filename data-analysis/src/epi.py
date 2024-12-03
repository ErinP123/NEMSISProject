import pandas as pd
import matplotlib.pyplot as plt
import scipy.stats as stats
from pscoreanalysis import clean_dataframe
import statsmodels.stats.proportion as proportion
import numpy as np

filepath='data-processing/data/processed/erin_trial2.pickle'
def makedfepi(filepath):
    df=clean_dataframe(filepath)
    df = df.drop(df[df['eMedications_03'].isin(["7701001", "7701003"])].index) #drops no knowledge
    df['Epi']=np.where(df['eMedications_03'].isin(['317361', '328316', '330545', '727345', '727316', '314610', '1375913', '3992', '214545', '1010751', '1010759', '727386', '727347', '452470', '328314']),1,0)
    df['eMedications_05']=df['eMedications_05'].astype(float) #need float for calculations
    return df


def compare_epi(filepath):
    """
Just analyzes epinephrine
    """
    df=makedfepi(filepath)
 
    group_counts = df.groupby('Urbanicity')['Epi'].agg(['sum', 'count'])
    group_counts['Percent'] = group_counts['sum'] / group_counts['count'] * 100  #gets percent

    # Create a contingency table
    contingency_table = pd.crosstab(df['Epi'], df['Urbanicity'])

    # Perform chi-square test Do we need to do this on the first page? Same code
    chi2, p, dof, expected = stats.chi2_contingency(contingency_table)

    # Two-sample proportion z-test (Urban vs Rural)
    urban_count = contingency_table.loc[1, 'Urban']
    rural_count = contingency_table.loc[1, 'Rural']
    urban_total = contingency_table.sum(axis=0)['Urban']
    rural_total = contingency_table.sum(axis=0)['Rural']
    stat, p_ztest = proportion.proportions_ztest([urban_count, rural_count], [urban_total, rural_total])

    print("\nEpinephrine Use Rates by Urbanicity:")
    print(group_counts)
    print("\nChi-Square Test Results:")
    print(f"Chi-Square Statistic: {chi2:.2f}, p-value: {p:.4f}")
    print("\nTwo-Sample Proportion Z-Test Results:")
    print(f"Z-Statistic: {stat:.2f}, p-value: {p_ztest:.4f}")

 
 

def convert_dose(dose, unit):
    '''converts dosage to standarize them'''
    if unit in ['3706021', '3706027']:  # ml and  mg
        return dose
    elif unit == '3706017':  # Micrograms 
        return dose * 0.001  
    elif unit == '3706001':  # Grams (g)
        return dose * 1000  
    elif unit == '3706035':  # Drops (gtts)
        return dose * 0.05 
    elif unit == '3706009':  # Liters (l)
        return dose * 1000  
    else:
        return np.nan 

    

def EpiDose(filepath):
    '''Get Dose'''
    #make usable data frames including standarizing dosages
    df=makedfepi(filepath)
    dfepi=df[['Urbanicity','eMedications_03', 'eMedications_05', 'eMedications_06', 'eArrest_12', 'Epi']]
    dfepi = dfepi[dfepi['eMedications_03'].isin(['317361', '328316', '330545', '727345', '727316', '314610', '1375913', '3992', '214545', '1010751', '1010759', '727386', '727347', '452470', '328314'])]
    dfepi['eMedications_05_standarized'] = dfepi.apply(lambda row: convert_dose(row['eMedications_05'], row['eMedications_06']), axis=1)
    dfepi = dfepi.dropna(subset=['eMedications_05_standarized'])
    #separate base on urbanicity for tscore
    dfurban=dfepi[dfepi['Urbanicity'].isin(['Urban'])]
    dfrural= dfepi[dfepi['Urbanicity'].isin(['Rural'])]
    #Remove outlier
    dfurban['z_scores'] = stats.zscore(dfurban['eMedications_05_standarized']) #fat outlier - refrenced Flights code
    dfurban = dfurban[np.abs(dfurban['z_scores']) <= 3]
    #Just to be consistant
    dfrural['z_scores'] = stats.zscore(dfrural['eMedications_05_standarized']) #fat outlier - refrenced Flights code
    dfrural = dfrural[np.abs(dfrural['z_scores']) <= 3]
    p_valueEpiDose = stats.ttest_ind(dfurban['eMedications_05_standarized'], dfrural['eMedications_05_standarized'])[1]
    #print 
    print(f"Average EpiDose for Urban Areas (mg): {dfurban['eMedications_05_standarized'].mean():.2f}")
    print(f"Average EpiDose for Rural Areas(mg): {dfrural['eMedications_05_standarized'].mean():.2f}")
    print(f"p-value for Dose Difference: {p_valueEpiDose:.4f}")

    

def roscandepi(filepath):
    '''see if analyzing epi v rosc is useful 
    can do this with EOE if that gets going'''
    dfepi=makedfepi(filepath) 
    dfepi=dfepi[['Urbanicity','eMedications_03', 'eMedications_05', 'eMedications_06', 'eArrest_12', 'Epi']]

    dfepi['Achieved ROSC']=np.where(dfepi['eArrest_12'].isin(['3012003', '3012005', '3012007']),1,0)

    contingency_table = pd.crosstab(dfepi['Epi'], dfepi['Achieved ROSC'])
    percent = pd.crosstab(dfepi['Epi'],dfepi['Achieved ROSC'], normalize='columns')*100

   
    chi2, p, dof, expected = stats.chi2_contingency(contingency_table)
    print("\nChi-Square Test Results For Achieving ROSC:")
    print('\nContingency Table (raw numbers):')
    print(contingency_table)
    print('\nContingency Table (Percents):')
    print(percent.round(2))
    
    print(f"\nChi-Square Stat: {chi2:.4f}")
    print(f"p-value: {p:.4f}")



def main():
    filepath='data-processing/data/processed/erin_trial2.pickle'
    compare_epi(filepath)
    EpiDose(filepath)
    roscandepi(filepath)

if __name__ == "__main__":
    main()  