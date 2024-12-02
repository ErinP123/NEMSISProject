# This code performs a similar function as the stata code of the article, Development 
# #of a Binary End-of-Event Outcome Indicator for the NEMSIS Public Release Research 
# #Dataset https://doi.org/10.1080/10903127.2020.1794435,# supplemental material, 
# Appendix A, for creating the end-of-event outcome indicator, 
# but in Python. It cleans and imputes the data and adds binary outcome predictions
# of (presumed) dead or alive based on specified criteria from the NEMSIS data dictionary
# and Tables 1 and 2 of the article.

import pandas as pd
import numpy as np

def rule_based_imputation(df):
    """
    Impute missing or conflicting values based on logical rules derived from NEMSIS data.
    Ensures all necessary elements are filled to calculate the binary outcome reliably.
    """
    # Fill missing systolic blood pressure (eVitals_06) with a medically viable range if feasible
    df['eVitals_06'] = df['eVitals_06'].fillna(120)  # Use median or expected range value
    df['eVitals_06'] = df['eVitals_06'].clip(lower=60, upper=280)  # Ensure valid range

    # Impute 'eArrest_03' (Resuscitation status) based on other fields
    df['eArrest_03'] = df['eArrest_03'].fillna(3003007)  # Assume "futility" for missing resuscitation status

    # Impute 'eDisposition_12' (Disposition) based on related fields
    df['eDisposition_12'] = df['eDisposition_12'].fillna(
        df['eArrest_03'].apply(lambda x: 4212013 if x == 3003007 else 4212025)  # Logic for alive or dead
    )

    # Handle missing 'eVitals_01' (Timestamp of vital signs)
    df['eVitals_01'] = pd.to_datetime(df['eVitals_01'], errors='coerce')
    df['eVitals_01'] = df['eVitals_01'].fillna(df['eTimes_11'])  # Use EMS arrival time if vital signs time is missing

    # Fill missing Urbanicity with "Unknown"
    df['Urbanicity'] = df['Urbanicity'].fillna("Unknown")

    return df

def binary_outcome(df):
    """
    Adds binary outcome predictions (alive/dead) to the dataframe based on specified criteria.
    """
    # Calculate SBP time difference in seconds
    df['sbp_time_diff'] = (pd.to_datetime(df['eTimes_11'], errors='coerce') - 
                           pd.to_datetime(df['eVitals_01'], errors='coerce')).dt.total_seconds()

    # Define presumptively dead
    df['dead'] = (
        (df['eDisposition_12'].isin([4212013, 4212015, 4212019])) |
        (df['eScene_08'] == 2708009) |
        (df['eSituation_13'] == 2813007) |
        (df['eDisposition_19'] == 4219007) |
        (df['eDisposition_21'] == 4221009) |
        (df['eArrest_16'].isin([3016001, 3016005])) |
        (df['eArrest_18'] == 3018003) |
        (df['eArrest_03'].isin([3003007, 3003009])) |
        (df['eArrest_12'] == 3012001) |
        (df['eArrest_17'].isin([9901001, 9901003, 9901035, 9901065, 9901067, 9901071]))
    ).astype(int)

    # Define presumptively alive
    df['alive'] = (
        (df['eArrest_01'] == 3001001) & (df['dead'] != 1)
    )
    df['alive'] |= (
        df['eDisposition_12'].isin([4212021, 4212025, 4212027, 4212029, 4212035, 4212037])
    )
    df['alive'] |= (
        ((df['sbp_time_diff'] < 180) & (df['sbp_time_diff'] > -60) & (df['eVitals_06'].between(60, 280)))
    )

    # Resolve conflicts and generate binary outcome
    df['binary_outcome'] = np.where(
        (df['dead'] == 1) & (df['alive'] == 0), 1,  # Dead if marked dead but not alive
        np.where((df['dead'] == 0) & (df['alive'] == 1), 0, np.nan)  # Alive if marked alive but not dead
    )

    return df

def main():
    # Load the preprocessed DataFrame
    df = pd.read_pickle('./data-processing/data/processed/cardiac_joins.pickle')

    # Perform rule-based imputation
    df = rule_based_imputation(df)

    # Apply outcome predictor logic
    df = binary_outcome(df)

    # Save the updated DataFrame
    df.to_pickle('./data-processing/data/processed/cardiac_joins_outcomes.pickle')
    print("Processed DataFrame saved with imputed values and binary outcome predictions.")

if __name__ == "__main__":
    main()

