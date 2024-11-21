import sqlite3
import pandas as pd

import json

con = sqlite3.connect('data/NEMSIS2022.db')
def make_dict():
    
    #Get Tables
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = [table[0] for table in cursor.fetchall()]

    db = {} #empty json

    for table in tables:
        cursor.execute(f"PRAGMA table_info({table});")
        columns = cursor.fetchall()
        info = [column[1] for column in columns]  # Just get column name
        db[table] = info

    output_file = "data/database_structure.json"
    with open(output_file, "w") as json_file:
        json.dump(db, json_file, indent=4)

    print(f"Database schema is saved to {output_file}")

    con.close()
   

def queryCE(con):
    '''Query ComputedElements for data excluding children or long run times'''
    con = sqlite3.connect('data/NEMSIS2022.db')
    query="""
    SELECT  "'PcrKey'", "'ageinyear'", "'Urbanicity'", "'EMSSystemResponseTimeMin'" FROM computed
    WHERE CAST("'ageinyear'"  AS INT)> 18 AND CAST("'EMSSceneResponseTimeMin'" AS INT)< 60;
      """
    dfCE = pd.read_sql_query(query, con)
    dfCE.to_pickle('data/dfCE.pkl')


def queryPUBPCREVENTS(con):
    '''query PubPCR excluding injurys'''
    query="""
    SELECT * FROM PUB_PCREVENTS
    WHERE  "'eArrest_01'" LIKE '%3001003%' OR "'eArrest_01'" LIKE '%3001005%'
    AND "'eArrest_02'" != '9922005' 
    AND ("'eDisposition_12'" LIKE '%4212013%' OR "'eDisposition_12'" LIKE '%4212017%' 
    OR "'eDisposition_12'" LIKE '%4212023%' OR "'eDisposition_12'" LIKE '%4212031%' 
    OR "'eDisposition_12'" LIKE '%4212033%' OR "'eDisposition_12'" LIKE '%4212035%' 
    OR "'eDisposition_12'" LIKE '%4212037%');

"""
    dfPPCR = pd.read_sql_query(query, con)
    dfPPCR.to_pickle('data/dfPPCR.pkl')

def queryFACTPCRARRESTRESUSCITATION(con):
    query="""
    SELECT "'eArrest_03'", "'PcrKey'"  FROM FACTPCRARRESTRESUSCITATION """
    dfFactPCRA = pd.read_sql_query(query, con)
    dfFactPCRA.to_pickle('data/dfFactPCRA.pkl')

def queryFACTPCRARRESTWITNESS(con):
    
    query="""SELECT "'eArrest_04'", "'PcrKey'"  FROM FACTPCRARRESTRESUSCITATION """

    dfFactWitness = pd.read_sql_query(query, con)
    dfFactWitness.to_pickle('data/dfFactWitness.pkl')

def queryFACTPCRARRESTCPRPROVIDED(con):
        query="""SELECT "'eArrest_09'", "'PcrKey'"  
        FROM FACTPCRARRESTRESUSCITATION """
        dfFactProvide = pd.read_sql_query(query, con)
        dfFactProvide.to_pickle('data/dfFactProvide.pkl')

def queryFACTPCRARRESTROSC(con):
    query="""SELECT "'eArrest_12'", "'PcrKey'"  
        FROM FACTPCRARRESTRESUSCITATION """
    dfFactRosc = pd.read_sql_query(query, con)
    dfFactRosc.to_pickle('data/dfFactRosc.pkl')

def queryFACTPCRMEDICATION(con):
    query="""SELECT "'eMedications_03'", "'PcrKey'"  
        FROM FACTPCRMEDICATION """
    dfFactMedication = pd.read_sql_query(query, con)
    dfFactMedication.to_pickle('data/dfFactMedication.pkl')

def queryFACTPCRPROCEDURE(con):
    query="""SELECT "'eProcedures_03'", "'PcrKey'"  
        FROM FACTPCRPROCEDURE """
    dfFactProcdure = pd.read_sql_query(query, con)
    dfFactProcdure.to_pickle('data/dfFactProcedure.pkl')

def queryFACTPCRVITAL(con):
    query="""SELECT "'eVitals_06'", "'PcrKey'"  
        FROM FACTPCRVITAL """
    dfFactVital = pd.read_sql_query(query, con)
    dfFactVital.to_pickle('data/dfFactVital.pkl')

def main():
    con = sqlite3.connect('data/NEMSIS2022.db')

    print("Making Files...")
    queryCE(con)
    queryPUBPCREVENTS(con)
    queryFACTPCRARRESTRESUSCITATION(con)
    queryFACTPCRARRESTWITNESS(con)
    queryFACTPCRARRESTCPRPROVIDED(con)
    queryFACTPCRARRESTROSC(con)
    queryFACTPCRMEDICATION(con)
    queryFACTPCRPROCEDURE(con)
    queryFACTPCRVITAL(con)

    print("Loading Files Files...")
    dfCE = pd.read_pickle('data/dfCE.pkl')
    dfPPCR = pd.read_pickle('data/dfPPCR.pkl')
    dfFactPCRA = pd.read_pickle('data/dfFactPCRA.pkl')
    dfFactWitness = pd.read_pickle('data/dfFactWitness.pkl')
    dfFactProvide = pd.read_pickle('data/dfFactProvide.pkl')
    dfFactRosc = pd.read_pickle('data/dfFactRosc.pkl')
    dfFactMedication = pd.read_pickle('data/dfFactMedication.pkl')
    dfFactProcedure = pd.read_pickle('data/dfFactProcedure.pkl')
    dfFactVital = pd.read_pickle('data/dfFactVital.pkl')

    print("Merging Files...")
    merged_df = dfCE.merge(dfPPCR, on='PcrKey', how='outer')
    merged_df = merged_df.merge(dfFactPCRA, on='PcrKey', how='outer')
    merged_df = merged_df.merge(dfFactWitness, on='PcrKey', how='outer')
    merged_df = merged_df.merge(dfFactProvide, on='PcrKey', how='outer')
    merged_df = merged_df.merge(dfFactRosc, on='PcrKey', how='outer')
    merged_df = merged_df.merge(dfFactMedication, on='PcrKey', how='outer')
    merged_df = merged_df.merge(dfFactProcedure, on='PcrKey', how='outer')
    merged_df = merged_df.merge(dfFactVital, on='PcrKey', how='outer')

    merged_df.to_pickle('data/merged_df.pkl')
    print("Merged DataFrame saved to 'data/merged_df.pkl'.")
    con.close()
if __name__ == "__main__":
    main()