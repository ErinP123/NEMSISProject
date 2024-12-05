import pandas as pd
import scipy.stats as stats
import sqlite3

con = sqlite3.connect('data-processing/data/csv/NEMSIS2022.db')
cursor = con.cursor()

# TOTAL CASES
queryR = 'SELECT COUNT (*) FROM rural_cardiac'
queryU = 'SELECT COUNT (*) FROM urban_cardiac'
cursor.execute(queryU)
urban_cases = cursor.fetchall()[0][0]
cursor.execute(queryR)
rural_cases = cursor.fetchall()[0][0]
con.close
total_cases = urban_cases + rural_cases
rural_perc = 100*(rural_cases/total_cases)
urban_perc = 100*(urban_cases/total_cases)

print('---------------------------------------------------------------------------------------------')
print('Total Included')
totals = f"All incidents: {total_cases} || Rural: {rural_cases}, {rural_perc:.2f}% || Urban: {urban_cases}, {urban_perc:.2f}%"
print(totals)
print('---------------------------------------------------------------------------------------------')

# function to generate chi-sq results given queries
# query for rural and query for urban
def r_u_chiSq(queryRural, queryUrban, heading_text):
    con = sqlite3.connect('data-processing/data/csv/NEMSIS2022.db')
    cursor = con.cursor()
    cursor.execute(queryRural)
    rural = cursor.fetchall()[0][0]

    cursor.execute(queryUrban)
    urban = cursor.fetchall()[0][0]

    total = rural+urban

    #calc percents
    rural_perc = (rural/rural_cases)*100
    urban_perc = (urban/urban_cases)*100
    total_perc = (total/total_cases)*100

    print(heading_text)
    result = f"All incidents: {total},{total_perc:.2f}% || Rural: {rural},{rural_perc:.2f}% || Urban: {urban},{urban_perc:.2f}%"
    print(result)

    table = [[rural, rural_cases], [urban, urban_cases]]
    x2, p, dof, expected = stats.chi2_contingency(table)

    print(f'Chi-squared statistic: {x2:.4f}')
    print(f'P-value: {p:.10f}')
    print('---------------------------------------------------------------------------------------------')

    con.close
    return

# function to generate t-test results given queries
# query for rural and query for urban
# includes feature name given "AS in query"
def r_u_ttest(queryRural, queryUrban, feature_name, heading_text):
    con = sqlite3.connect('data-processing/data/csv/NEMSIS2022.db')
    cursor = con.cursor()
    dfR = pd.read_sql_query(queryRural, con)
    av_R = dfR[feature_name].mean()

    dfU = pd.read_sql_query(queryUrban, con)
    av_U = dfU[feature_name].mean()

    dfT = pd.concat([dfR,dfU])
    av = dfT[feature_name].mean()
    p_valueAge = stats.ttest_ind(dfU[feature_name], dfR[feature_name])[1]
    print(heading_text)
    result = f'All Cases: {av:.2f} || Rural Cases: {av_R:.2f} || Urban Cases: {av_U:.2f}'
    print(result)
    print(f't-Test P Score {p_valueAge:.8f}')
    print('---------------------------------------------------------------------------------------------')
    con.close
    return
