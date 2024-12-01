import pandas as pd
import numpy as np

def clean_dataframe(filepath='./data-processing/data/processed/erin_test.pickle'):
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
        'eVitals_06', 'eArrest_17'
    ]
    for col in columns_to_clean:
        # Convert to string first, then clean
        df[col] = df[col].astype(str).str.replace(r'\s+', '', regex=True).str.strip()

    # Convert relevant columns to numeric
    columns_to_convert = [
        "eScene_08", "eSituation_13", "eDisposition_12", "eDisposition_19",
        "eArrest_03", "eArrest_12", "eArrest_17",
        "eArrest_16", "eArrest_18", "eArrest_01", "eVitals_06"
    ]
    for col in columns_to_convert:
        df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0).astype(int)

    return df


def generate_intermediate_variables(df):
    """Generate intermediate columns for 'presumptively dead' and 'alive' criteria."""
    
    # CPR not attempted due to futility or DNR
    df['arrest03dead'] = ((df['eArrest_03'] == 3003007) | (df['eArrest_03'] == 3003009)).astype(int)

    # Resuscitation attempt documented
    df['arrest03resus'] = df['eArrest_03'].isin([3003001, 3003003, 3003005]).astype(int)

    # Resuscitation without ROSC
    df['arrest12dead'] = (df['eArrest_12'] == 3012001).astype(int)

    # Non-perfusing rhythm at destination
    df['arrest17dead'] = df['eArrest_17'].isin(
        [9901001, 9901003, 9901035, 9901065, 9901067, 9901071]
    ).astype(int)

    # Perfusing VT rhythm
    df['arrest17alive'] = (df['eArrest_17'] == 9901069).astype(int)

    # Organized rhythm
    df['arrest17organized'] = df['eArrest_17'].isin(
        [9901007, 9901009, 9901011, 9901021, 9901041, 9901043, 
         9901047, 9901049, 9901059]
    ).astype(int)
    
    return df


def handle_sbp_logic(df):
    """Handle systolic blood pressure logic and arrival time."""
    # Filter valid SBP values
    valid_sbp_values = {7701001, 7701003, 880109, 8801023, 8801005}
    df = df[~df['eVitals_06'].isin(valid_sbp_values)]

    # Drop invalid time entries
    df = df[~df['eVitals_01'].isin(["Not Applicable", "Not Recorded"])]
    
    # Convert eVitals_01 to datetime
    df['sbptime'] = pd.to_datetime(df['eVitals_01'], errors='coerce')
    
    # Sort and keep the last SBP reading per patient
    df = df.sort_values(['PCRKey', 'sbptime'], ascending=[True, False])
    df = df.drop_duplicates(subset=['PCRKey'])
    
    # Rename column for clarity
    df.rename(columns={'eVitals_06': 'last_sbp'}, inplace=True)

    return df


def combine_logic(df):
    """Combine intermediate variables for presumptive outcomes."""
    # Combine dead criteria
    df['dead'] = 0
    dead_criteria = [
        (df['eScene_08'] == 2708009),
        (df['eSituation_13'] == 2813007),
        (df['eDisposition_12'].isin([4212013, 4212015, 4212019])),
        (df['eDisposition_19'] == 4219007),
        (df['eArrest_16'].isin([3016001, 3016005])),
        (df['eArrest_18'] == 3018003),
        (df['arrest03dead'] == 1),
        (df['arrest12dead'] == 1),
        (df['arrest17dead'] == 1),
    ]
    df.loc[np.logical_or.reduce(dead_criteria), 'dead'] = 1

    # Combine alive criteria
    df['alive'] = 0
    alive_criteria = [
        ((df['eArrest_01'] == 3001001) & (df['dead'] != 1)),
        (df['eArrest_16'] == 3016011)
        (df['arrest17alive'] == 1),
        ((df['arrest17organized'] == 1) & (df['dead'] != 1)),
        (df['eArrest_18'] == 3018007),
        (df['eDisposition_12'].isin(
            [4212021, 4212025, 4212027, 4212033, 4212035, 4212037]
        )),
        (df['eDisposition_19'].isin([4219003, 4219005])),
        ((df['last_sbp'] >= 60) & (df['last_sbp'] <= 280))
    ]
    df.loc[np.logical_or.reduce(alive_criteria), 'alive'] = 1

    # Resolve conflicts
    df['binary'] = np.nan
    df.loc[(df['dead'] == 1) & (df['alive'] == 0), 'binary'] = 0  # Confirmed dead
    df.loc[(df['alive'] == 1) & (df['dead'] == 0), 'binary'] = 1  # Confirmed alive

    return df



def main():
    
    # Load and clean the DataFrame
    df = clean_dataframe()
    
    # # Generate intermediate variables
    # df = generate_intermediate_variables(df)

    # # Handle SBP logic (assumes valid `eVitals_06` and `eVitals_01`)
    # df_sbp = handle_sbp_logic(df)

    # # Merge SBP data back into the main dataset
    # df = df.merge(df_sbp[['PCRKey', 'last_sbp']], on='PCRKey', how='left')

    # # Combine logic for final outcomes
    # df = combine_logic(df)

    # # View the final dataset with binary outcomes
    # print(df[['PCRKey', 'dead', 'alive', 'binary']])

    # Save the updated DataFrame
    df.to_csv('./data-processing/data/processed/cardiac_joins_outcomes.csv')
    print(df.columns)

if __name__ == "__main__":
    main()

