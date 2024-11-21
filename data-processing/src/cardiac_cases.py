import sqlite3
import pandas as pd


# Create your connection.
filepath = 'data-processing/data/csv/NEMSIS2022.db'
con = sqlite3.connect(filepath)
query = '''
SELECT computed.`'PcrKey'`
FROM computed
INNER JOIN PUB_PCREVENTS ON computed.`'PcrKey'`=PUB_PCREVENTS.`'PcrKey'`
WHERE 
    CAST(computed.`'ageinyear'` AS INTEGER) > 18
    AND CAST(computed.`'EMSSystemResponseTimeMin'` AS INTEGER) < 60
    AND
    (PUB_PCREVENTS.`'eArrest_01'` LIKE '%3001003%' OR PUB_PCREVENTS.`'eArrest_01'` LIKE '%3001005%'
    AND PUB_PCREVENTS.`'eArrest_02'` != '9922005' 
    AND (PUB_PCREVENTS.`'eDisposition_12'` LIKE '%4212013%' OR PUB_PCREVENTS.`'eDisposition_12'` LIKE '%4212017%' 
    OR PUB_PCREVENTS.`'eDisposition_12'` LIKE '%4212023%' OR PUB_PCREVENTS.`'eDisposition_12'` LIKE '%4212031%' 
    OR PUB_PCREVENTS.`'eDisposition_12'` LIKE '%4212033%' OR PUB_PCREVENTS.`'eDisposition_12'` LIKE '%4212035%' 
    OR PUB_PCREVENTS.`'eDisposition_12'` LIKE '%4212037%'));
'''

df = pd.read_sql_query(query, con)
#print(df)
df.to_pickle('data-processing/data/processed/cardiacPcrKey.pickle')
