import analysis_tests as tests

# Acheived ROSC - chi-squared
# if you don't include the code for ROSC on arrival (code-3012005)
# at ED percents look closer to article
# do they consider ROSC at ED to be outside scope of EMS event?
queryR_rosc = '''SELECT COUNT (*) FROM rural_cardiac
WHERE rural_cardiac."'PcrKey'" IN 
    (SELECT FACTPCRARRESTROSC."'PcrKey'" FROM FACTPCRARRESTROSC
    WHERE FACTPCRARRESTROSC."'eArrest_12'" LIKE '%3012005%'
    OR FACTPCRARRESTROSC."'eArrest_12'" LIKE '%3012007%')
'''

queryU_rosc = '''SELECT COUNT (*) FROM urban_cardiac
WHERE urban_cardiac."'PcrKey'" IN 
    (SELECT FACTPCRARRESTROSC."'PcrKey'" FROM FACTPCRARRESTROSC
    WHERE FACTPCRARRESTROSC."'eArrest_12'" LIKE '%3012005%'
    OR FACTPCRARRESTROSC."'eArrest_12'" LIKE '%3012007%')
'''
tests.r_u_chiSq(queryR_rosc, queryU_rosc, 'Achieved ROSC')

#TODO - PRESUMED ALIVE BASED ON ZACH'S SCRIPT/IMPUTATION - add imputation to rural/urban table

# Age in years, mean (SD) 
# comparable results to article
queryR_age = '''SELECT CAST("'ageinyear'" AS INTEGER) AS age FROM computed
WHERE computed."'PcrKey'" IN rural_cardiac'''
queryU_age = '''SELECT CAST("'ageinyear'" AS INTEGER) AS age FROM computed
WHERE computed."'PcrKey'" IN urban_cardiac'''

tests.r_u_ttest(queryR_age, queryU_age, 'age', 'Average Ages')

# Percent male
# almost exactly same as article
queryR_male = '''SELECT COUNT (*) FROM rural_cardiac
WHERE rural_cardiac."'PcrKey'" IN 
    (SELECT PUB_PCREVENTS."'PcrKey'" FROM PUB_PCREVENTS
    WHERE PUB_PCREVENTS."'ePatient_13'" LIKE '%9906003%');
'''

queryU_male = '''SELECT COUNT (*) FROM urban_cardiac
WHERE urban_cardiac."'PcrKey'" IN 
    (SELECT PUB_PCREVENTS."'PcrKey'" FROM PUB_PCREVENTS
    WHERE PUB_PCREVENTS."'ePatient_13'" LIKE '%9906003%');
'''

tests.r_u_chiSq(queryR_male, queryU_male, 'Male Patients')

# Public setting, chi-sq
# find code for eScene_09 public setting


# Response time in minutes, mean (SD T-test)
queryR_time = '''SELECT CAST("'EMSSystemResponseTimeMin'" AS INTEGER) AS time FROM computed
WHERE computed."'PcrKey'" IN rural_cardiac'''
queryU_time = '''SELECT CAST("'EMSSystemResponseTimeMin'" AS INTEGER) AS time FROM computed
WHERE computed."'PcrKey'" IN urban_cardiac'''

tests.r_u_ttest(queryR_time, queryU_time, 'time', 'Average Response Times')

# ALS level of care, n (%)
queryR_ALS = '''SELECT COUNT (*) FROM rural_cardiac
WHERE rural_cardiac."'PcrKey'" IN 
    (SELECT PUB_PCREVENTS."'PcrKey'" FROM PUB_PCREVENTS
    WHERE PUB_PCREVENTS."'eResponse_15'" LIKE '%2215009%'
    OR PUB_PCREVENTS."'eResponse_15'" LIKE '%2215011%'
    OR PUB_PCREVENTS."'eResponse_15'" LIKE '%2215013%'
    OR PUB_PCREVENTS."'eResponse_15'" LIKE '%2215015%'
    OR PUB_PCREVENTS."'eResponse_15'" LIKE '%2215017%'
    OR PUB_PCREVENTS."'eResponse_15'" LIKE '%2215019%');
'''

queryU_ALS = '''SELECT COUNT (*) FROM urban_cardiac
WHERE urban_cardiac."'PcrKey'" IN 
    (SELECT PUB_PCREVENTS."'PcrKey'" FROM PUB_PCREVENTS
    WHERE PUB_PCREVENTS."'eResponse_15'" LIKE '%2215009%'
    OR PUB_PCREVENTS."'eResponse_15'" LIKE '%2215011%'
    OR PUB_PCREVENTS."'eResponse_15'" LIKE '%2215013%'
    OR PUB_PCREVENTS."'eResponse_15'" LIKE '%2215015%'
    OR PUB_PCREVENTS."'eResponse_15'" LIKE '%2215017%'
    OR PUB_PCREVENTS."'eResponse_15'" LIKE '%2215019%');
'''

tests.r_u_chiSq(queryR_ALS, queryU_ALS, 'ALS Level of Care')


# CPR prior to EMS arrival, n (%)
# eArrest_20 does not appear to be in public dataset


# Patient transported to hospital, n (%)
queryR_dest = '''SELECT COUNT (*) FROM rural_cardiac
WHERE rural_cardiac."'PcrKey'" IN 
    (SELECT PUB_PCREVENTS."'PcrKey'" FROM PUB_PCREVENTS
    WHERE PUB_PCREVENTS."'eDisposition_21'" LIKE '%4221003%'
    OR PUB_PCREVENTS."'eDisposition_21'" LIKE '%4221005%');
'''

queryU_dest = '''SELECT COUNT (*) FROM urban_cardiac
WHERE urban_cardiac."'PcrKey'" IN 
    (SELECT PUB_PCREVENTS."'PcrKey'" FROM PUB_PCREVENTS
    WHERE PUB_PCREVENTS."'eDisposition_21'" LIKE '%4221003%'
    OR PUB_PCREVENTS."'eDisposition_21'" LIKE '%4221005%');
'''

tests.r_u_chiSq(queryR_dest, queryU_dest, 'Transported to Hospital')

# Arrest witnessed by EMS, n (%)
queryR_witness = '''SELECT COUNT (*) FROM rural_cardiac
WHERE rural_cardiac."'PcrKey'" IN 
    (SELECT FACTPCRARRESTWITNESS."'PcrKey'" FROM FACTPCRARRESTWITNESS
    WHERE FACTPCRARRESTWITNESS."'eArrest_04'" LIKE '%3004005%');
'''

queryU_witness = '''SELECT COUNT (*) FROM urban_cardiac
WHERE urban_cardiac."'PcrKey'" IN 
    (SELECT FACTPCRARRESTWITNESS."'PcrKey'" FROM FACTPCRARRESTWITNESS
    WHERE FACTPCRARRESTWITNESS."'eArrest_04'" LIKE '%3004005%');
'''

tests.r_u_chiSq(queryR_witness, queryU_witness, 'Arrest Witnessed by EMS')

# Shockable initial rhythm, n (%)
queryR_shock = '''SELECT COUNT (*) FROM rural_cardiac
WHERE rural_cardiac."'PcrKey'" IN 
    (SELECT FACTPCRARRESTWITNESS."'PcrKey'" FROM FACTPCRARRESTWITNESS
    WHERE FACTPCRARRESTWITNESS."'eArrest_04'" LIKE '%3004005%');
'''

queryU_shock = '''SELECT COUNT (*) FROM urban_cardiac
WHERE urban_cardiac."'PcrKey'" IN 
    (SELECT FACTPCRARRESTWITNESS."'PcrKey'" FROM FACTPCRARRESTWITNESS
    WHERE FACTPCRARRESTWITNESS."'eArrest_04'" LIKE '%3004005%');
'''

tests.r_u_chiSq(queryR_shock, queryU_shock, 'Shockable Initial Rhythm')

# Epinephrine administered, n (%)

# Mechanical CPR, n (%)
# Check in with Erin about the codes in Filter_Features.md

queryR_CPR = '''SELECT COUNT (*) FROM rural_cardiac
WHERE rural_cardiac."'PcrKey'" IN 
    (SELECT FACTPCRARRESTCPRPROVIDED."'PcrKey'" FROM FACTPCRARRESTCPRPROVIDED
    WHERE FACTPCRARRESTCPRPROVIDED."'eArrest_09'" LIKE '%3009003%'
    OR FACTPCRARRESTCPRPROVIDED."'eArrest_09'" LIKE '%3009005%'
    OR FACTPCRARRESTCPRPROVIDED."'eArrest_09'" LIKE '%3009007%'
    OR FACTPCRARRESTCPRPROVIDED."'eArrest_09'" LIKE '%3009015%');
'''

queryU_CPR = '''SELECT COUNT (*) FROM urban_cardiac
WHERE urban_cardiac."'PcrKey'" IN 
    (SELECT FACTPCRARRESTCPRPROVIDED."'PcrKey'" FROM FACTPCRARRESTCPRPROVIDED
    WHERE FACTPCRARRESTCPRPROVIDED."'eArrest_09'" LIKE '%3009003%'
    OR FACTPCRARRESTCPRPROVIDED."'eArrest_09'" LIKE '%3009005%'
    OR FACTPCRARRESTCPRPROVIDED."'eArrest_09'" LIKE '%3009007%'
    OR FACTPCRARRESTCPRPROVIDED."'eArrest_09'" LIKE '%3009015%');
'''

tests.r_u_chiSq(queryR_CPR, queryU_CPR, 'Mechanical CPR')
