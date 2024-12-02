# This code performs a similar function as the stata code of the article, Development 
# #of a Binary End-of-Event Outcome Indicator for the NEMSIS Public Release Research 
# #Dataset https://doi.org/10.1080/10903127.2020.1794435,# supplemental material, 
# Appendix A, for creating the end-of-event outcome indicator, 
# but in Python. It cleans the data and adds binary outcome predictions
# of (presumed) dead or alive based on specified criteria from the NEMSIS data dictionary
# and Tables 1 and 2 of the article.

import pandas as pd
import numpy as np

def clean_dataframe(filepath='./data-processing/data/processed/cardiac_joins.pickle'):
    """
    Cleans the dataframe by removing spaces, fixing data types, and 
    converting relevant columns to numeric types.
    """
    # Load and clean data
    df = pd.read_pickle(filepath)
    df.columns = df.columns.str.replace(r'["\']', '', regex=True)
    
    # Ensure 'Urbanicity' column is treated as a string
    df['Urbanicity'] = df['Urbanicity'].astype(str)
    df = df.drop(df[df['Urbanicity'].str.strip() == ''].index)
    df['Urbanicity'] = df['Urbanicity'].str.strip()
    
    # Convert 'ageinyear' to integers
    df['ageinyear'] = df['ageinyear'].astype(int)
    
    # Ensure 'EMSSystemResponseTimeMin' is treated as a string before applying string operations
    df['EMSSystemResponseTimeMin'] = df['EMSSystemResponseTimeMin'].astype(str).str.replace('. ', '')
    df = df.drop(df[df['EMSSystemResponseTimeMin'].str.strip() == ''].index)
    df['EMSSystemResponseTimeMin'] = df['EMSSystemResponseTimeMin'].astype(float)

    # Clean up specific columns
    columns_to_clean = [
        'eArrest_01', 'eArrest_02', 'eArrest_05', 'eArrest_11', 'eArrest_16',
        'eArrest_18', 'eDisposition_12', 'eDisposition_19', 'eOutcome_01',
        'eOutcome_02', 'ePatient_13', 'eResponse_15', 'eScene_08', 'eScene_09',
        'eSituation_02', 'eSituation_13', 'eArrest_03', 'eArrest_04',
        'eArrest_09', 'eArrest_12', 'eMedications_03', 'eProcedures_03',
        'eVitals_06', 'eArrest_17', 'eVitals_01', 'eTimes_11'
    ]
    for col in columns_to_clean:
        # Convert to string first, then clean
        df[col] = df[col].astype(str).str.replace(r'\s+', '', regex=True).str.strip()

    # Convert relevant columns to numeric, except eVitals_01 and eTimes_11
    columns_to_convert = [
        "eScene_08", "eSituation_13", "eDisposition_12", "eDisposition_19",
        "eArrest_03", "eArrest_12", "eArrest_17", "eArrest_16",
        "eArrest_18", "eArrest_01", "eVitals_06"
    ]
    for col in columns_to_convert:
        df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0).astype(int)

    # Ensure eVitals_01 and eTimes_11 are in datetime format
    df['eVitals_01'] = pd.to_datetime(df['eVitals_01'], errors='coerce')
    df['eTimes_11'] = pd.to_datetime(df['eTimes_11'], errors='coerce')

    return df

def outcome_predictor(df):
    """
    Adds binary outcome predictions (alive/dead) to the dataframe based on specified criteria.
    """
    # Calculate SBP time difference in seconds
    df['sbp_time_diff'] = (df['eTimes_11'] - df['eVitals_01']).dt.total_seconds()

    # Define presumptively dead
    df['dead'] = (
        (df['eDisposition_12'].isin([4212013, 4212015, 4212019])) |  # Dead at the scene
        (df['eScene_08'] == 2708009) |  # Black triage tag
        (df['eSituation_13'] == 2813007) |  # Initial patient acuity marked as dead
        (df['eDisposition_19'] == 4219007) |  # Dead at disposition
        (df['eDisposition_21'] == 4221009) |  # Destination was a morgue
        (df['eArrest_16'].isin([3016001, 3016005])) |  # Resuscitation discontinued due to DNR or signs of death
        (df['eArrest_18'] == 3018003) |  # Cardiac arrest expired in the field
        (df['eArrest_03'].isin([3003007, 3003009])) |  # Resuscitation not attempted due to futility or DNR
        (df['eArrest_12'] == 3012001) |  # No return of spontaneous circulation
        (df['eArrest_17'].isin([9901001, 9901003, 9901035, 9901065, 9901067, 9901071]))  # Non-perfusing rhythm
    ).astype(int)

    # Define presumptively alive
    df['alive'] = (
        (df['eArrest_01'] == 3001001) & (df['dead'] != 1)  # Check on eArrest_01 and ensure dead != 1
    )
    df['alive'] |= (
        df['eArrest_17'].isin([9901007, 9901009, 9901011, 9901021, 9901041, 9901043, 9901047, 9901049, 9901059]) &
        (df['dead'] != 1)  # Check on eArrest_17 for organized rhythms and ensure dead != 1
    )
    df['alive'] |= (
        (df['eDisposition_12'] == 4212033) &  # Check on eDisposition_12
        (~df['eArrest_03'].isin([1])) & (~df['eProcedures_03'].isin([1])) &  # Ensure no resuscitation attempts
        (~df['eArrest_01'].isin([3001003, 3001005])) &  # Ensure no cardiac arrest codes
        (df['dead'] != 1)  # Ensure not dead
    )
    df['alive'] |= (
        (df['eArrest_16'] == 3016011) |  # ROSC documented
        (df['eArrest_18'] == 3018007) |  # ROSC in the field
        (df['eDisposition_12'].isin([4212021, 4212025, 4212027, 4212029, 4212035, 4212037])) |  # Various live dispositions
        (df['eDisposition_19'].isin([4219003, 4219005])) |  # Lower acuity patient dispositions
        ((df['sbp_time_diff'] < 180) & (df['sbp_time_diff'] > -60) & (df['eVitals_06'].between(60, 280)))  # Viable SBP range
    )

    # Resolve conflicts and generate binary outcome
    df['binary_outcome'] = np.where(
        (df['dead'] == 1) & (df['alive'] == 0), 1,  # Dead if marked dead but not alive
        np.where((df['dead'] == 0) & (df['alive'] == 1), 0, np.nan)  # Alive if marked alive but not dead
    )

    return df

def main():
    # Load and clean the DataFrame
    df = clean_dataframe(filepath='./data-processing/data/processed/cardiac_joins.pickle')
    
    # Apply outcome predictor
    df = outcome_predictor(df)

if __name__ == "__main__":
    main()
