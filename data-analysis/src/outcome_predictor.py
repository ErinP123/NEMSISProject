######## THE CODE BELOW IS A WORK IN PROGRESS AND NOT ACCURATE ENOUGH TO BE USED IN THE FINAL ANALYSIS ########
#
 
  

# This code performs a similar function as the stata code of the article, Development 
# of a Binary End-of-Event Outcome Indicator for the NEMSIS Public Release Research 
# Dataset https://doi.org/10.1080/10903127.2020.1794435, Supplemental Material, 
# Appendix A, for creating the end-of-event outcome indicator, 
# but in Python. It cleans and adds binary outcome predictions
# of (presumed) dead or alive based on specified criteria from the NEMSIS Data Dictionary
# and Tables 1 and 2 of the article.

import pandas as pd
import numpy as np

# Clean DataFrame Function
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
    
     # Check for missing columns and handle
    missing_columns = [col for col in columns_to_clean if col not in df.columns]
    if missing_columns:
        print(f"Warning: The following expected columns are missing from the file: {missing_columns}")
        for col in missing_columns:
            # Add missing columns with NaN values
            df[col] = np.nan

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
    Adds intermediate variables per Stata logic.
    """

    def ensure_column_exists(dataframe, column_name):
        if column_name not in dataframe.columns:
            print(f"Warning: Column '{column_name}' is missing. Creating it with NaN values.")
            dataframe[column_name] = np.nan

    # Ensure all required columns are present
    required_columns = [
        'eArrest_03', 'eProcedures_03', #'eProcedure_02',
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
        df['eProcedures_03'].isin([429283006, 89666000, 426220008]) #&
        #(df['eProcedures_02'] != 9923003)
    ).astype(int)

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


# Add binary outcomes
def binary_outcome(df):
    """
    Adds binary outcome predictions and intermediate variables to the dataframe.
    """

    # Add intermediate variables
    df = add_intermediate_variables(df)

    # Presumptively dead logic
    df['dead'] = (
        (df['eDisposition_12'].isin([4212013, 4212015, 4212019])) |
        (df['eScene_08'] == 2708009) |
        (df['eSituation_13'] == 2813007) |
        (df['eDisposition_19'] == 4219007) |
        (df['eDisposition_21'] == 4221009) |
        (df['eArrest_16'].isin([3016001, 3016005])) |
        (df['eArrest_18'] == 3018003) |
        (df['arrest03dead'] == 1) |
        (df['arrest12dead'] == 1) |
        (df['arrest17dead'] == 1)
    ).astype(int)

    # SBP and time difference
    if 'eVitals_01' in df.columns and 'eTimes_11' in df.columns:
        df['sbp_time_diff'] = (df['eTimes_11'] - df['eVitals_01']).dt.total_seconds()
    else:
        df['sbp_time_diff'] = np.nan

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

    if 'sbp_time_diff' in df.columns and 'eVitals_06' in df.columns:
        df['alive'] |= (
            (df['eVitals_06'].between(60, 280)) &
            (df['sbp_time_diff'] < 180) &
            (df['sbp_time_diff'] > -60)
        )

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

    df['binary_outcome'] = df.apply(resolve_binary_outcome, axis=1)

    return df

# Main Function
def main():
    # Load and clean the DataFrame
    df = clean_dataframe(filepath='./data-processing/data/processed/cardiac_joins.pickle')

    # Apply outcome predictor logic
    df = binary_outcome(df)

    # Save the updated DataFrame
    df.to_csv('./data-processing/data/processed/cardiac_joins_outcomesssss.csv', index=False)
    print("Updated dataset saved with binary outcome predictions.")

if __name__ == "__main__":
    main()




# # Binary Outcome Function
# def binary_outcome(df):
#     """
#     Adds binary outcome predictions (alive/dead) to the dataframe based on specified criteria.
#     """

#     # Calculate SBP time difference only if both eVitals_01 and eTimes_11 are present
#     if 'eVitals_01' in df.columns and 'eTimes_11' in df.columns:
#         df['sbp_time_diff'] = (df['eTimes_11'] - df['eVitals_01']).dt.total_seconds()
#     else:
#         df['sbp_time_diff'] = np.nan  # Default to NaN if either column is missing

#     # Define presumptively dead
#     df['dead'] = (
#         (df['eDisposition_12'].isin([4212013, 4212015, 4212019])) |
#         (df['eScene_08'] == 2708009) |
#         (df['eSituation_13'] == 2813007) |
#         (df['eDisposition_19'] == 4219007) |
#         (df['eDisposition_21'] == 4221009) |
#         (df['eArrest_16'].isin([3016001, 3016005])) |
#         (df['eArrest_18'] == 3018003) |
#         (df['eArrest_03'].isin([3003007, 3003009])) |
#         (df['eArrest_12'] == 3012001) |
#         (df['eArrest_17'].isin([9901001, 9901003, 9901035, 9901065, 9901067, 9901071]))
#     ).astype(int)

#     # Define presumptively alive
#     df['alive'] = (
#         (df['eArrest_01'] == 3001001) & (df['dead'] != 1)  # No cardiac arrest documented -  False & False (row 2 csv)
#     )
#     df['alive'] |= (
#         ~df['eArrest_01'].isin([3001003, 3001005])  # No indication of arrest before or after EMS arrival - ~True - False
#     )
#     df['alive'] |= (
#         ~df['eArrest_03'].isin([3003001, 3003003, 3003005])  # No defibrillation, ventilation, or compressions - ~True - False
#     )
#     df['alive'] |= (
#         df['eArrest_16'] == 3016011  # ROSC due to resuscitation - False 
#     )
#     df['alive'] |= (
#         df['eArrest_17'] == 9901069  # Perfusing rhythm (VT with pulse)
#     )
#     df['alive'] |= (
#         df['eArrest_17'].isin([9901007, 9901009, 9901011, 9901021, 9901041, 9901043, 9901047, 9901049, 9901059]) & (df['dead'] != 1) # Organized rhythm
#     )
#     df['alive'] |= (
#         df['eArrest_18'] == 3018007  # ROSC in field
#     )
#     df['alive'] |= (
#         df['eDisposition_12'].isin([4212021, 4212025, 4212027, 4212029, 4212035, 4212037])  # Disposition criteria
#     )
#     df['alive'] |= (
#         df['eDisposition_12'].isin([4212033]) & (df['dead'] != 1)  # Disposition criteria - False and True = False?
#     )
#     df['alive'] |= (
#         df['eDisposition_19'].isin([4219003, 4219005])  # Lower acuity/emergent
#     )
#     df['alive'] |= (
#         ~df['eProcedures_03'].isin([426220008, 450661000124102, 429283006, 89666000])  # No CPR/defibrillation under procedures   -    
#     )
#     if 'sbp_time_diff' in df.columns and 'eVitals_06' in df.columns:
#         df['alive'] |= (
#             (df['eVitals_06'].between(60, 280)) & (df['sbp_time_diff'] < 180) & (df['sbp_time_diff'] > -60)
#         )  # Viable SBP and timing criteria

#     # Convert alive to integers (1 for True, 0 for False)
#     df['alive'] = df['alive'].astype(int)

#     # Resolve conflicts and generate binary outcome as 1 (alive) or 0 (dead)
#     def resolve_binary_outcome(row):
#         if row['dead'] == 1 and row['alive'] == 0:
#             return 1  # Dead
#         elif row['dead'] == 0 and row['alive'] == 1:
#             return 0  # Alive
#         else:
#             return np.nan  # Unresolved conflicts

#     df['binary_outcome'] = df.apply(resolve_binary_outcome, axis=1)

#     return df

# # Main Function
# def main():
#     # Load and clean the DataFrame
#     df = clean_dataframe(filepath='./data-processing/data/processed/cardiac_joins.pickle')
    
#     # Apply outcome predictor logic
#     df = binary_outcome(df)

#     # Save the updated DataFrame
#     df.to_csv('./data-processing/data/processed/cardiac_joins_outcomessss.csv', index=False)
#     print("Updated dataset saved with binary outcome predictions.")

# if __name__ == "__main__":
#     main()

