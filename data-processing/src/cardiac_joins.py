import sqlite3
import pandas as pd

filepath = 'data-processing/data/csv/NEMSIS2022.db'
con = sqlite3.connect(filepath)
# For explanation of filters see Filter_Features.md
query = '''
SELECT 
    computed.`'PcrKey'`,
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
    PUB_PCREVENTS.`'eDisposition_21'`,
    PUB_PCREVENTS.`'ePayment_50'`,
    PUB_PCREVENTS.`'eResponse_05'`,
    PUB_PCREVENTS.`'eResponse_07'`,
    PUB_PCREVENTS.`'eTimes_11'`, 
    FACTPCRARRESTRESUSCITATION.`'eArrest_03'`, 
    FACTPCRARRESTWITNESS.`'eArrest_04'`, 
    FACTPCRARRESTCPRPROVIDED.`'eArrest_09'`, 
    FACTPCRARRESTROSC.`'eArrest_12'`, 
    FACTPCRMEDICATION.`'eMedications_03'`, 
    FACTPCRMEDICATION.`'eMedications_05'`,
    FACTPCRMEDICATION.`'eMedications_06'`,
    FACTPCRPROCEDURE.`'eProcedures_02'`,
    FACTPCRPROCEDURE.`'eProcedures_03'`, 
    FACTPCRVITAL.`'eVitals_06'`,
    FACTPCRVITAL.`'eVitals_01'`,
    FACTPCRARRESTRHYTHMDESTINATION.`'eArrest_17'`
FROM computed
    INNER JOIN PUB_PCREVENTS ON computed.`'PcrKey'`=PUB_PCREVENTS.`'PcrKey'`
    INNER JOIN FACTPCRARRESTRESUSCITATION ON computed.`'PcrKey'`=FACTPCRARRESTRESUSCITATION.`'PcrKey'`
    LEFT JOIN FACTPCRARRESTWITNESS ON computed.`'PcrKey'`=FACTPCRARRESTWITNESS.`'PcrKey'`
    LEFT JOIN FACTPCRARRESTCPRPROVIDED ON computed.`'PcrKey'`=FACTPCRARRESTCPRPROVIDED.`'PcrKey'`
    LEFT JOIN FACTPCRARRESTROSC ON computed.`'PcrKey'`=FACTPCRARRESTROSC.`'PcrKey'`
    LEFT JOIN FACTPCRMEDICATION ON computed.`'PcrKey'`=FACTPCRMEDICATION.`'PcrKey'`
    LEFT JOIN FACTPCRPROCEDURE ON computed.`'PcrKey'`=FACTPCRPROCEDURE.`'PcrKey'`
    LEFT JOIN FACTPCRVITAL ON computed.`'PcrKey'`=FACTPCRVITAL.`'PcrKey'`
    LEFT JOIN FACTPCRARRESTRHYTHMDESTINATION ON computed.`'PcrKey'`=FACTPCRARRESTRHYTHMDESTINATION.`'PcrKey'`
WHERE 
    CAST(computed.`'ageinyear'` AS INTEGER) > 18
    AND CAST(computed.`'EMSSystemResponseTimeMin'` AS INTEGER) < 60
    AND CAST(computed.`'EMSSystemResponseTimeMin'` AS INTEGER) > -1
    AND (PUB_PCREVENTS.`'eArrest_01'` LIKE '%3001003%' OR PUB_PCREVENTS.`'eArrest_01'` LIKE '%3001005%')   
    AND PUB_PCREVENTS.`'eArrest_02'` NOT LIKE '%30022015%' 
    AND ( 
    PUB_PCREVENTS.`'eDisposition_12'` LIKE '%4212017%'
    OR PUB_PCREVENTS.`'eDisposition_12'` LIKE '%4212033%')
    AND (FACTPCRARRESTRESUSCITATION.`'eArrest_03'` LIKE '%3003001%' OR FACTPCRARRESTRESUSCITATION.`'eArrest_03'` LIKE '%3003003%' OR FACTPCRARRESTRESUSCITATION.`'eArrest_03'` LIKE '%3003005%')
    AND PUB_PCREVENTS."'eResponse_05'" LIKE '%2205001%'
    AND PUB_PCREVENTS."'eSituation_02'" LIKE '%9922001%'
GROUP BY computed.`'PcrKey'`;
'''

df = pd.read_sql_query(query, con)
df.to_pickle('data-processing/data/processed/cardiac_joins.pickle')


