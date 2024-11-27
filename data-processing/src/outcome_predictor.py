import pandas as pd
import numpy as np

# Load the merged DataFrame
df = pd.read_pickle('data/processed/cardiac_joins.pickle')
df.head()

# Define the function to impute binary outcomes


# def outcome_indicator(row):
#     # Criteria for "presumptively dead"
#     if (
#         # MCI triage classification: deceased
#         row.get("escene_08") == 2708009 or
#         row.get("esituation_13") == 2813007 or  # Initial patient acuity: dead
#         # Dead at scene, no/with resuscitation
#         row.get("edisposition_12") in [4212013, 4212015, 4212019] or
#         row.get("edisposition_19") == 4219007 or  # Final patient acuity: dead
#         row.get("edisposition_21") == 4221009 or  # Destination: morgue
#         # Resuscitation not attempted due to DNR/futility
#         row.get("earrest_03") in [3003007, 3003009] or
#         row.get("earrest_12") == 3012001 or  # Resuscitation without ROSC
#         # Non-perfusing rhythm
#         row.get("earrest_17") in [9901001, 9901003, 9901035, 9901065, 9901067, 9901071] or
#         # Resuscitation discontinued (DNR/obvious death)
#         row.get("earrest_16") in [3016001, 3016005] or
#         # End of cardiac arrest: expired in field
#         row.get("earrest_18") == 3018003
#     ):
#         return 0  # Presumptively dead

#     # Criteria for "presumptively alive"
#     if (
#         (row.get("earrest_01") == 3001001 and not any([
#             row.get("edisposition_12") in [4212013, 4212015, 4212019],
#             row.get("earrest_03") in [3003007, 3003009]
#         ])) or  # No dead criteria + cardiac arrest documented as "No"
#         # Resuscitation discontinued due to ROSC
#         row.get("earrest_16") == 3016011 or
#         row.get("earrest_17") == 9901069 or  # Perfusing rhythm with pulse
#         # End of cardiac arrest: ROSC in field
#         row.get("earrest_18") == 3018007 or
#         # Patient treated/released
#         row.get("edisposition_12") in [4212021, 4212025, 4212027, 4212033, 4212035, 4212037] or
#         # Final acuity: yellow/green
#         row.get("edisposition_19") in [4219003, 4219005] or
#         (60 <= row.get("evitals_06", 0) <= 280)  # Viable systolic BP
#     ):
#         return 1  # Presumptively alive

#     # If no criteria met, return NaN
#     return np.nan


# # Apply the function to the dataset
# df['end_of_event'] = df.apply(outcome_indicator, axis=1)

# # Impute missing values using the most frequent class or another strategy
# most_frequent_class = df['end_of_event'].mode()[0]
# df['end_of_event'].fillna(most_frequent_class, inplace=True)

# # Save the updated DataFrame
# df.to_pickle('data/processed/cardiac_joins_indicated.pickle')
# print("Updated DataFrame saved to 'data/processed/cardiac_joins_indicated.pickle'.")
