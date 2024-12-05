import sqlite3
import pandas as pd

# Delete tables if they already exist
query_rural_drop = 'DROP TABLE IF EXISTS rural_cardiac'
query_urban_drop = 'DROP TABLE IF EXISTS urban_cardiac'
query_rural_data_drop = 'DROP TABLE IF EXISTS rural_data'
query_urban_data_drop = 'DROP TABLE IF EXISTS urban_data'

# Query to generate table of rural cardiac cases based on
# Filter criteria in WHERE statement
query_rural_table = '''
CREATE TABLE IF NOT EXISTS rural_cardiac AS 
SELECT PUB_PCREVENTS."'PcrKey'"
FROM PUB_PCREVENTS
WHERE 
    (PUB_PCREVENTS.`'eArrest_01'` LIKE '%3001003%' OR PUB_PCREVENTS.`'eArrest_01'` LIKE '%3001005%')   
    AND PUB_PCREVENTS.`'eArrest_02'` NOT LIKE '%30022015%' 
    AND ( 
    PUB_PCREVENTS.`'eDisposition_12'` LIKE '%4212017%'
    OR PUB_PCREVENTS.`'eDisposition_12'` LIKE '%4212033%')
    AND PUB_PCREVENTS."'eResponse_05'" LIKE '%2205001%'
    AND PUB_PCREVENTS."'eSituation_02'" LIKE '%9922001%'
    AND PUB_PCREVENTS."'PcrKey'" IN 
        (SELECT computed."'PcrKey'" FROM computed 
        WHERE 
        CAST(computed."'ageinyear'" AS INTEGER) > 18
        AND CAST(computed."'EMSSystemResponseTimeMin'" AS INTEGER) < 60
        AND CAST(computed."'EMSSystemResponseTimeMin'" AS INTEGER) > -1
        AND computed."'Urbanicity'" LIKE '%RURAL%' OR computed."'Urbanicity'" LIKE '%WILDERNESS%')
    AND PUB_PCREVENTS."'PcrKey'" IN 
        (SELECT FACTPCRARRESTRESUSCITATION."'PcrKey'" 
        FROM FACTPCRARRESTRESUSCITATION
        WHERE
        FACTPCRARRESTRESUSCITATION."'eArrest_03'" LIKE '%3003001%' OR 
        FACTPCRARRESTRESUSCITATION."'eArrest_03'" LIKE '%3003003%' OR 
        FACTPCRARRESTRESUSCITATION."'eArrest_03'" LIKE '%3003005%');'''

# Query to generate table of urban cardiac cases based on
# Filter criteria in WHERE statement
# Can modify those criteria and re-run
query_urban_table = '''
CREATE TABLE IF NOT EXISTS urban_cardiac AS 
SELECT PUB_PCREVENTS."'PcrKey'"
FROM PUB_PCREVENTS
WHERE 
    (PUB_PCREVENTS.`'eArrest_01'` LIKE '%3001003%' OR PUB_PCREVENTS.`'eArrest_01'` LIKE '%3001005%')   
    AND PUB_PCREVENTS.`'eArrest_02'` NOT LIKE '%30022015%' 
    AND ( 
    PUB_PCREVENTS.`'eDisposition_12'` LIKE '%4212017%'
    OR PUB_PCREVENTS.`'eDisposition_12'` LIKE '%4212033%')
    AND PUB_PCREVENTS."'eResponse_05'" LIKE '%2205001%'
    AND PUB_PCREVENTS."'eSituation_02'" LIKE '%9922001%'
    AND PUB_PCREVENTS."'PcrKey'" IN 
        (SELECT computed."'PcrKey'" FROM computed 
        WHERE 
        CAST(computed."'ageinyear'" AS INTEGER) > 18
        AND CAST(computed."'EMSSystemResponseTimeMin'" AS INTEGER) < 60
        AND CAST(computed."'EMSSystemResponseTimeMin'" AS INTEGER) > -1
        AND computed."'Urbanicity'" LIKE '%URBAN%')
    AND PUB_PCREVENTS."'PcrKey'" IN 
        (SELECT FACTPCRARRESTRESUSCITATION."'PcrKey'" 
        FROM FACTPCRARRESTRESUSCITATION
        WHERE
        FACTPCRARRESTRESUSCITATION."'eArrest_03'" LIKE '%3003001%' OR 
        FACTPCRARRESTRESUSCITATION."'eArrest_03'" LIKE '%3003003%' OR 
        FACTPCRARRESTRESUSCITATION."'eArrest_03'" LIKE '%3003005%');'''

# Two ways to access data faster
# 1 - data table added to db with target features
#       modify target features for analysis
# 2 - pickle file to use as df without sql queries

# Execute queries
filepath = 'data-processing/data/csv/NEMSIS2022.db'
con = sqlite3.connect(filepath)
cursor = con.cursor()
print('Making table with PcrKeys for rural cardiac arrest events.')
cursor.execute(query_rural_drop)
cursor.execute(query_rural_table)

print('Making table with PcrKeys for urban cardiac arrest events.')
cursor.execute(query_urban_drop)
cursor.execute(query_urban_table)

# Commit the changes
con.commit()

# Close the connection
con.close()
