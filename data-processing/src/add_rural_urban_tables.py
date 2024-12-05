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
    PUB_PCREVENTS.`'eDisposition_12'` LIKE '%4212013%'
    OR PUB_PCREVENTS.`'eDisposition_12'` LIKE '%4212017%'
    OR PUB_PCREVENTS.`'eDisposition_12'` LIKE '%4212019%'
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
    PUB_PCREVENTS.`'eDisposition_12'` LIKE '%4212013%'
    OR PUB_PCREVENTS.`'eDisposition_12'` LIKE '%4212017%'
    OR PUB_PCREVENTS.`'eDisposition_12'` LIKE '%4212019%'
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

# Save as comprehensive table for faster querying during analysis
query_rural_data = '''
CREATE TABLE IF NOT EXISTS rural_data AS 
SELECT 
    rural_cardiac."'PcrKey'"
    computed.`'Ageinyear'`, 
    computed.`'EMSSystemResponseTimeMin'`, 
    computed.`'Urbanicity'`, 
    PUB_PCREVENTS.`'eArrest_01'`, 
    PUB_PCREVENTS.`'eArrest_02'`, 
    PUB_PCREVENTS.`'eArrest_05'`, 
    PUB_PCREVENTS.`'eArrest_11'`, 
    PUB_PCREVENTS.`'eArrest_16'`,  
    PUB_PCREVENTS.`'eArrest_18'`, 
    PUB_PCREVENTS.`'eDisposition_12'`,
    PUB_PCREVENTS.`'eDisposition_19'`, 
    PUB_PCREVENTS.`'eOutcome_01'`,
    PUB_PCREVENTS.`'eOutcome_02'`, 
    PUB_PCREVENTS.`'ePatient_13'`, 
    PUB_PCREVENTS.`'eResponse_15'`, 
    PUB_PCREVENTS.`'eScene_08'`,
    PUB_PCREVENTS.`'eScene_09'`, 
    PUB_PCREVENTS.`'eSituation_02'`, 
    PUB_PCREVENTS.`'eSituation_13'`, 
    FACTPCRARRESTRESUSCITATION.`'eArrest_03'`, 
    FACTPCRARRESTWITNESS.`'eArrest_04'`, 
    FACTPCRARRESTCPRPROVIDED.`'eArrest_09'`, 
    FACTPCRARRESTROSC.`'eArrest_12'`, 
    FACTPCRMEDICATION.`'eMedications_03'`, 
    FACTPCRMEDICATION.`'eMedications_05'`,
    FACTPCRMEDICATION.`'eMedications_06'`,
    FACTPCRPROCEDURE.`'eProcedures_03'`, 
    FACTPCRVITAL.`'eVitals_06'`,
    FACTPCRARRESTRHYTHMDESTINATION.`'eArrest_17'`
FROM rural_cardiac
    LEFT JOIN computed on rural_cardiac.`'PcrKey' = computed.`'PcrKey'
    LEFT JOIN PUB_PCREVENTS ON rural_cardiac.`'PcrKey'=PUB_PCREVENTS.`'PcrKey'`
    LEFT JOIN FACTPCRARRESTRESUSCITATION ON rural_cardiac.`'PcrKey'=FACTPCRARRESTRESUSCITATION.`'PcrKey'`
    LEFT JOIN FACTPCRARRESTWITNESS ON rural_cardiac.`'PcrKey'=FACTPCRARRESTWITNESS.`'PcrKey'`
    LEFT JOIN FACTPCRARRESTCPRPROVIDED ON rural_cardiac.`'PcrKey'=FACTPCRARRESTCPRPROVIDED.`'PcrKey'`
    LEFT JOIN FACTPCRARRESTROSC ON rural_cardiac.`'PcrKey'=FACTPCRARRESTROSC.`'PcrKey'`
    LEFT JOIN FACTPCRMEDICATION ON rural_cardiac.`'PcrKey'=FACTPCRMEDICATION.`'PcrKey'`
    LEFT JOIN FACTPCRPROCEDURE ON rural_cardiac.`'PcrKey'=FACTPCRPROCEDURE.`'PcrKey'`
    LEFT JOIN FACTPCRVITAL ON rural_cardiac.`'PcrKey'`=FACTPCRVITAL.`'PcrKey'`
    LEFT JOIN FACTPCRARRESTRHYTHMDESTINATION ON rural_cardiac.`'PcrKey'=FACTPCRARRESTRHYTHMDESTINATION.`'PcrKey'`
GROUP BY urban_cardiac."'PcrKey'";'''

query_urban_data ='''
CREATE TABLE IF NOT EXISTS urban_data AS 
SELECT 
    urban_cardiac."'PcrKey'"
    computed.`'Ageinyear'`, 
    computed.`'EMSSystemResponseTimeMin'`, 
    computed.`'Urbanicity'`, 
    PUB_PCREVENTS.`'eArrest_01'`, 
    PUB_PCREVENTS.`'eArrest_02'`, 
    PUB_PCREVENTS.`'eArrest_05'`, 
    PUB_PCREVENTS.`'eArrest_11'`, 
    PUB_PCREVENTS.`'eArrest_16'`,  
    PUB_PCREVENTS.`'eArrest_18'`, 
    PUB_PCREVENTS.`'eDisposition_12'`,
    PUB_PCREVENTS.`'eDisposition_19'`, 
    PUB_PCREVENTS.`'eOutcome_01'`,
    PUB_PCREVENTS.`'eOutcome_02'`, 
    PUB_PCREVENTS.`'ePatient_13'`, 
    PUB_PCREVENTS.`'eResponse_15'`, 
    PUB_PCREVENTS.`'eScene_08'`,
    PUB_PCREVENTS.`'eScene_09'`, 
    PUB_PCREVENTS.`'eSituation_02'`, 
    PUB_PCREVENTS.`'eSituation_13'`, 
    FACTPCRARRESTRESUSCITATION.`'eArrest_03'`, 
    FACTPCRARRESTWITNESS.`'eArrest_04'`, 
    FACTPCRARRESTCPRPROVIDED.`'eArrest_09'`, 
    FACTPCRARRESTROSC.`'eArrest_12'`, 
    FACTPCRMEDICATION.`'eMedications_03'`, 
    FACTPCRMEDICATION.`'eMedications_05'`,
    FACTPCRMEDICATION.`'eMedications_06'`,
    FACTPCRPROCEDURE.`'eProcedures_03'`, 
    FACTPCRVITAL.`'eVitals_06'`,
    FACTPCRARRESTRHYTHMDESTINATION.`'eArrest_17'`
FROM urban_cardiac
    LEFT JOIN computed on urban_cardiac.`'PcrKey' = computed.`'PcrKey'
    LEFT JOIN PUB_PCREVENTS ON urban_cardiac.`'PcrKey'=PUB_PCREVENTS.`'PcrKey'`
    LEFT JOIN FACTPCRARRESTRESUSCITATION ON urban_cardiac.`'PcrKey'=FACTPCRARRESTRESUSCITATION.`'PcrKey'`
    LEFT JOIN FACTPCRARRESTWITNESS ON urban_cardiac.`'PcrKey'=FACTPCRARRESTWITNESS.`'PcrKey'`
    LEFT JOIN FACTPCRARRESTCPRPROVIDED ON urban_cardiac.`'PcrKey'=FACTPCRARRESTCPRPROVIDED.`'PcrKey'`
    LEFT JOIN FACTPCRARRESTROSC ON urban_cardiac.`'PcrKey'=FACTPCRARRESTROSC.`'PcrKey'`
    LEFT JOIN FACTPCRMEDICATION ON urban_cardiac.`'PcrKey'=FACTPCRMEDICATION.`'PcrKey'`
    LEFT JOIN FACTPCRPROCEDURE ON urban_cardiac.`'PcrKey'=FACTPCRPROCEDURE.`'PcrKey'`
    LEFT JOIN FACTPCRVITAL ON urban_cardiac.`'PcrKey'`=FACTPCRVITAL.`'PcrKey'`
    LEFT JOIN FACTPCRARRESTRHYTHMDESTINATION ON urban_cardiac.`'PcrKey'=FACTPCRARRESTRHYTHMDESTINATION.`'PcrKey'`
GROUP BY urban_cardiac."'PcrKey'";'''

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
