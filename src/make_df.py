import sqlite3
import pandas as pd

import json


def make_dict():
    con = sqlite3.connect('data/NEMSIS2022.db')
    cursor = con.cursor()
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

        

def queryCE():
    '''Query ComputedElements for data excluding children or long run times'''
    con = sqlite3.connect('data/NEMSIS2022.db')
    cursor = con.cursor()
    query="""
    SELECT * FROM computed
    WHERE CAST("'ageinyear'" > 18 AS INT) AND CAST("'EMSSceneResponseTimeMin'" AS INT)< 60;
      """
    dfCE = pd.read_sql_query(query, con)
    dfCE.to_pickle('data/dfCE.pkl')


def queryPUBPCREVENTS():
    '''query PubPCR excluding injurys'''
    query="""
    SELECT * FROM PUB_PCREVENTS
    WHERE "'eArrest_01'" = 3001003 OR "'eArrest_01'" = 3001005
        AND  "'eSituation_02'" != 9922005;

"""
    dfPPCR = pd.read_sql_query(query, con)
    dfPPCR.to_pickle('data/dfPPCR.pkl')



