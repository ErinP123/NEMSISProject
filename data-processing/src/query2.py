import sqlite3
import pandas as pd

filepath = 'data-processing/data/csv/NEMSIS2022.db'
con = sqlite3.connect(filepath)
query1 = 'PRAGMA table_info(Pub_PCREVENTS);'
query = '''
SELECT 
    `'PcrKey'`,
    `'eArrest_01'`, 
    `'eArrest_02'`, 
    `'eArrest_05'`, 
    `'eArrest_11'`, 
    `'eArrest_16'`, 
    `'eArrest_18'`, 
    `'eDisposition_12'`,
    `'eDisposition_19'`, 
    `'eOutcome_01'`,
    `'eOutcome_02'`, 
    `'ePatient_13'`, 
    `'eResponse_15'`, 
    `'eScene_08'`,
    `'eScene_09'`, 
    `'eSituation_02'`, 
    `'eSituation_13'` 
FROM 
    PUB_PCREVENTS
WHERE 
    `'eArrest_01'` LIKE '%3001003%' OR `'eArrest_01'` LIKE '%3001005%'
    AND `'eArrest_02'` != '9922005' 
    AND (`'eDisposition_12'` LIKE '%4212013%' OR `'eDisposition_12'` LIKE '%4212017%' 
    OR `'eDisposition_12'` LIKE '%4212023%' OR `'eDisposition_12'` LIKE '%4212031%' 
    OR `'eDisposition_12'` LIKE '%4212033%' OR `'eDisposition_12'` LIKE '%4212035%' 
    OR `'eDisposition_12'` LIKE '%4212037%')
'''
# `'eArrest_17'`, not in this table, find where this is
# might need to add in criteria for eSituation_02?

df = pd.read_sql_query(query, con)
#print(df)
df.to_pickle('data-processing/data/processed/query2.pickle')

