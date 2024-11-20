import sqlite3
import pandas as pd


# Create your connection.
filepath = 'data-processing/data/csv/NEMSIS2022.db'
con = sqlite3.connect(filepath)
#query1 = 'PRAGMA table_info(Computed);'
query = '''
SELECT `'PcrKey'`, `'ageinyear'`, `'Urbanicity'`, `'EMSSystemResponseTimeMin'`
FROM 
    Computed
WHERE 
    CAST(`'ageinyear'` AS INTEGER) > 18
    AND CAST(`'EMSSystemResponseTimeMin'` AS INTEGER) < 60
'''

df = pd.read_sql_query(query, con)
#print(df)
df.to_pickle('data-processing/data/processed/query1.pickle')
