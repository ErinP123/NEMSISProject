#THE CODE BELOW IS NOT ACCURATE ENOUGH TO BE USED IN THE FINAL ANALYSIS FOR STAKEHOLDER USE
#See outcome_indicator.md for details, challenges and possible solutions

######################################################################################################################
  
# This code attempts to replicate the Stata code of the article, Development 
# of a Binary End-of-Event Outcome Indicator for the NEMSIS Public Release Research 
# Dataset https://doi.org/10.1080/10903127.2020.1794435, Supplemental Material, 
# Appendix A, for creating the end-of-event outcome indicator, 
# in Python. It cleans and adds binary outcome predictions
# of (presumed) dead or alive based on specified criteria from the NEMSIS Data Dictionary

import pandas as pd
import numpy as np
import scipy.stats as stats
from pscoreanalysis import clean_dataframe

# Clean DataFrame Function
def convert_data(filepath='./data-processing/data/processed/cardiac_joins.pickle'): # Check that the path is correct
    """
    Cleans the dataframe by removing spaces, fixing data types, and 
    converting relevant columns to numeric types.
    """
    df=clean_dataframe(filepath)

    # Clean up specific columns with expected values and convert to numeric types 
    columns_to_clean = ['eVitals_01', 'eTimes_11']
    
    # Check for missing columns and add them with NaN values 
    # missing_columns = [col for col in columns_to_clean if col not in df.columns]
    # if missing_columns:
    #     print(f"Warning: The following expected columns are missing from the file: {missing_columns}")
    #     for col in missing_columns:
    #         # Add missing columns with NaN values 
    #         df[col] = np.nan

    # Clean up columns with expected values and convert to numeric types 
    for col in columns_to_clean:
        if col in df.columns:
            # Convert to string first, then clean
            df[col] = df[col].astype(str).str.replace(r'\s+', '', regex=True).str.strip()

    # Convert relevant columns to numeric, except eVitals_01 and eTimes_11
    columns_to_convert = [
        "eScene_08", "eSituation_13", "eDisposition_12", "eDisposition_19",
        "eArrest_03", "eArrest_12", "eArrest_17", "eArrest_16",
        "eArrest_18", "eArrest_01", "eVitals_06"
    ]
    
    # Convert to numeric and fill missing values with 0 
    for col in columns_to_convert:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0).astype(int)

    # Ensure eVitals_01 and eTimes_11 are in datetime format if present
    if 'eVitals_01' in df.columns:
        df['eVitals_01'] = pd.to_datetime(df['eVitals_01'], errors='coerce')
    if 'eTimes_11' in df.columns:
        df['eTimes_11'] = pd.to_datetime(df['eTimes_11'], errors='coerce')

    return df

# Add intermediate variables
def add_intermediate_variables(df):
    """
    Adds intermediate variables per Stata Code logic.
    """
    #Ensure column exists and add it with NaN values if missing 
    def ensure_column_exists(dataframe, column_name):
        if column_name not in dataframe.columns:
            print(f"Warning: Column '{column_name}' is missing. Creating it with NaN values.")
            dataframe[column_name] = np.nan

    # Ensure all required columns are present in the dataframe
    required_columns = [
        'eArrest_03', 'eProcedures_03', 
        'eArrest_12', 'eArrest_17'
    ]
    for col in required_columns:
        ensure_column_exists(df, col)

    # Futility and DNR (futile and dnr) 
    df['futile'] = (df['eArrest_03'] == 3003007).astype(int)
    df['dnr'] = (df['eArrest_03'] == 3003009).astype(int)
    df['arrest03dead'] = ((df['futile'] == 1) | (df['dnr'] == 1)).astype(int)

    # Resuscitation attempt documented in arrest fields (arrest3resus) 
    df['arrest3resus'] = (
        df['eArrest_03'].isin([3003001, 3003003, 3003005])
    ).astype(int)

    # CPR or Defib documented as a procedure (proc03resus) 
    df['proc03resus'] = (
        df['eProcedures_03'].isin([429283006, 89666000, 426220008]))
  

    # Arrest cases with no ROSC (arrest12dead) 
    df['arrest12dead'] = (df['eArrest_12'] == 3012001).astype(int)

    # Non-perfusing rhythm at ED arrival (arrest17dead) 
    df['arrest17dead'] = df['eArrest_17'].isin([
        9901001, 9901003, 9901035, 9901065, 9901067, 9901071
    ]).astype(int)

    # Perfusing VT at ED arrival (arrest17alive) 
    df['arrest17alive'] = (df['eArrest_17'] == 9901069).astype(int)

    # Organized rhythm at ED arrival (arrest17organized) 
    df['arrest17organized'] = df['eArrest_17'].isin([
        9901007, 9901009, 9901011, 9901021, 9901041, 9901043,
        9901047, 9901049, 9901059
    ]).astype(int)

    return df

# Binary Outcome Function 
def binary_outcome(df):
    """
    Adds binary outcome predictions and intermediate variables to the dataframe.
    """

    # Add intermediate variables per Stata Code logic 
    df = add_intermediate_variables(df)

    # Presumptively dead logic 
    df['dead'] = (
        (df['eDisposition_12'].isin([4212013, 4212015, 4212019])) |
        (df['eScene_08'] == 2708009) |
        (df['eSituation_13'] == 2813007) |
        (df['eDisposition_19'] == 4219007) |
        #(df['eDisposition_21'] == 4221009) |
        (df['eArrest_16'].isin([3016001, 3016005])) |
        (df['eArrest_18'] == 3018003) |
        (df['arrest03dead'] == 1) |
        (df['arrest12dead'] == 1) |
        (df['arrest17dead'] == 1)
    ).astype(int)

    # SBP and time difference logic - 
    # if 'eVitals_01' in df.columns and 'eTimes_11' in df.columns:
    #     df['sbp_time_diff'] = (df['eTimes_11'] - df['eVitals_01']).dt.total_seconds()
    # else:
    #     df['sbp_time_diff'] = np.nan

    # Presumptively alive logic 
    df['alive'] = (
        (df['eArrest_01'] == 3001001) & (df['dead'] != 1) |
        (df['eArrest_16'] == 3016011) |
        (df['arrest17alive'] == 1) |
        ((df['arrest17organized'] == 1) & (df['dead'] != 1)) |
        (df['eArrest_18'] == 3018007) |
        (df['eDisposition_12'].isin([4212021, 4212025, 4212027, 4212029, 4212035, 4212037])) |
        (df['eDisposition_19'].isin([4219003, 4219005])) |
        (
            df['eDisposition_12'] == 4212033 &
            (df['arrest3resus'] != 1) &
            (df['proc03resus'] != 1) &
            (df['eArrest_01'] != 3001003) &
            (df['eArrest_01'] != 3001005) &
            (df['dead'] != 1)
        )
    ).astype(int)

    # Additional SBP and time difference logic  - This if statement was added, since 'eVitals_06' was not present in the pickle file at the time this was tested
    # if 'sbp_time_diff' in df.columns and 'eVitals_06' in df.columns:
    #     df['alive'] |= (
    #         (df['eVitals_06'].between(60, 280)) &
    #         (df['sbp_time_diff'] < 180) &
    #         (df['sbp_time_diff'] > -60)
    #    )

    # Convert alive to integers (1 for True, 0 for False)
    df['alive'] = df['alive'].astype(int)

    # Resolve conflicts for binary outcome 
    def resolve_binary_outcome(row):
        if row['dead'] == 1 and row['alive'] == 0:
            return 1  # Dead
        elif row['dead'] == 0 and row['alive'] == 1:
            return 0  # Alive
        else:
            return np.nan  # Unresolved conflicts

    # Apply the resolve_binary_outcome function to the DataFrame 
    df['binary_outcome'] = df.apply(resolve_binary_outcome, axis=1)

    return df

def outcome_predict(df):
    '''analysis of prediction quick from ep'''
    contingency_table=pd.crosstab(df['binary_outcome'], df['Urbanicity'],margins=True)
    percent = pd.crosstab(df['binary_outcome'], df['Urbanicity'], normalize='columns',margins=True)*100

    contingency_table.rename(index={0: 'Alive', 1: 'Dead'},inplace=True)
    percent.rename(index={0: 'Alive', 1: 'Dead'},inplace=True)
    chi2, p, dof, expected = stats.chi2_contingency(contingency_table)
    print("\nChi-Square Test Results For End of Event:")
    print('\nContingency Table(raw numbers):')
    print(contingency_table)
    print('\nContingency Table(Percents):')
    print(percent.round(2))

    print(f"\n Chi-Square Stat : {chi2:.4f} ")
    print(f"p-score: {p:.4f}")


# Main Function 
def main():
    # Load and clean the DataFrame 
    df = convert_data(filepath='./data-processing/data/processed/cardiac_joins.pickle') # Check that the path is correct

    # Apply outcome predictor logic 
    df = binary_outcome(df)
    #print('Saving to new pickle file...')
    # Save the DataFrame with binary outcome predictions to a csv for reviewing and testing purposes
    #df.to_pickle('./data-processing/data/processed/cardiac_joins_outcomes.pickle')
    outcome_predict(df)

if __name__ == "__main__":
    main()
