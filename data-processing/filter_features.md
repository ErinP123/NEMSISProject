## Filtering Methodology

This database is built using 18 tables (targeted tables in the data processing Makefile). These tables were included because they included features that the stakeholder expressed interest in. 

- Pub_PCRevents
- ComputedElements
- FACTPCRARRESTROSC
- FACTPCRARRESTWITNESS
- FACTPCRMEDICATION
- FACTPCRALCOHOLDRUGUSEINDICATOR
- FACTPCRARRESTCPRPROVIDED
- FACTPCRARRESTRESUSCITATION
- FACTPCRDISPATCHDELAY
- FACTPCRPRIMARYIMPRESSION
- FACTPCRPRIMARYSYMPTOM
- FACTPCRRESPONSEDELAY
- FACTPCRSCENEDELAY
- FACTPCRTRANSPORTDELAY
- FACTPCRVITAL
- FACTPCRPROCEDURE
- PCRPATIENTRACEGROUP
- FACTPCRARRESTRHYTHMDESTINATION

## Filtering to the Cardiac Cases
In order to replicate the analysis conducted in the referenced study of the 2018 NEMSIS data, we made a pickle file with the necessary data features and cases. To identify the essential filtering criteria to make the pickle file we used the [Nemesis Data Dictionary](https://nemsis.org/media/nemsis_v3/release-3.5.1/DataDictionary/PDFHTML/EMSDEMSTATE/NEMSISDataDictionary.pdf). It was necessary to infer from the methods described in the paper to filter relevant cardiac arrest cases from the full dataset. See our explanation of the filtering below. 

Example of the filtering criteria from the WHERE clause in cardiac_joins.py which produces the data-processing/data/processed/cardiac_joins.pickle.

```
    WHERE
    CAST(computed.`'ageinyear'` AS INTEGER) > 18
    AND CAST(computed.`'EMSSystemResponseTimeMin'` AS INTEGER) < 60
    AND CAST(computed.`'EMSSystemResponseTimeMin'` AS INTEGER) > -1
    AND (PUB_PCREVENTS.`'eArrest_01'` LIKE '%3001003%' OR PUB_PCREVENTS.`'eArrest_01'` LIKE '%3001005%')   
    AND PUB_PCREVENTS.`'eArrest_02'` NOT LIKE '%30022015%' 
    AND ( 
    PUB_PCREVENTS.`'eDisposition_12'` LIKE '%4212013%'
    OR PUB_PCREVENTS.`'eDisposition_12'` LIKE '%4212017%'
    OR PUB_PCREVENTS.`'eDisposition_12'` LIKE '%4212019%'
    OR PUB_PCREVENTS.`'eDisposition_12'` LIKE '%4212033%')
    AND (FACTPCRARRESTRESUSCITATION.`'eArrest_03'` LIKE '%3003001%' OR FACTPCRARRESTRESUSCITATION.`'eArrest_03'` LIKE '%3003003%' OR FACTPCRARRESTRESUSCITATION.`'eArrest_03'` LIKE '%3003005%')
    AND PUB_PCREVENTS."'eResponse_05'" LIKE '%2205001%'
    AND PUB_PCREVENTS."'eSituation_02'" LIKE '%9922001%'
```

### Pediatric Cases
We filtered out pediatric cases 
- Table: ComputedElements 
  - 'ageinyear'>18
  
### EMS Response Time 
We were only looking at a response time of less than an hour
- Table: ComputedElements
  - EMSSceneResponseTimeMin < 60
  - EMSSceneResponseTimeMin > -1 (this seemed to remove null data)

### Cardiac Arrest Event
We included 
- Table: PUB_PCREVENTS
    - eArrest_01
        - 3001003
        - 3001005

### Injury Report
We only excluded trauma events 
- Table: PUB_PCREVENTS
    - eArrest_02
        - 30022015

### Was CPR Attempted? 
We only incuded cases where CPR was attempted 
- Table : FACTPCRARRESTRESUSCITATION
    - eArrest_03
        - 3003001
        - 3003003
        - 3003005
    
### Not a 911 Scene/Required Transport

AND PUB_PCREVENTS."'eResponse_05'" LIKE '%2205001%'

We included the following codes based on the article explanation
- Table: PUB_PCREVENTS
    - eDisposition_12
        - 4212033 - Transported by EMS
        - 4212017 - Patient Dead at Scene-Resuscitation Attempted (With Transport)
        - 4212013 - Patient Dead at Scene-No Resuscitation Attempted (With Transport)
        - 4212019 - Patient Dead at Scene-Resuscitation Attempted (Without Transport)

### Ruling Out Injury as Source of Cardiac Event
- Table: PUB_PCREVENTS
    - eSituation_02
        - 9922001

## Codes used for Analysis 

### Epinephrine 
  After consulting the NEMSIS database and RXNow we defined epinephrine use as
- Table : FACTPCRMEDICATION
  - eMedications_03
    - 317361
    - 328316
    - 330545
    - 727345 
    - 727316
    - 314610
    - 1375913
    - 3992 
    - 214545 
    - 1010751
    - 1010759
    - 727386
    - 727347 
    - 452470 
    - 328314

### Advanced Life Support
Included the following Codes
- Table : PUB_PCREVENTS
  - eResponse_15
    - 2215009 ALS-AEMT
    - 2215011 ALS-Intermediate
    - 2215013 ALS-Paramedic
    - 2215015 ALS-Community Paramedicine
    - 2215017 ALS-Nurse
    - 2215019 ALS-Physician
  
### Witnessed Event
- Table : FACTPCRARRESTWITNESS
  - eArrest_04
    - 3004005 Witnessed by Healthcare Provider

### Use of Mechanical CPR
- Table : FACTPCRARRESTCPRPROVIDED
  - eArrest_09
    - 3009003 Compressions-External Band Type Device
    - 3009005 Compressions-External Plunger Type Device
    - 3009007 Compressions-External Thumper Type Device
    - 3009015 Ventilation-Impedance Threshold Device

## Had A Shockable Rhythm
- Table : PUB_PCREVENTS
  - eArrest_11
    - 3011009 Unknown AED Shockable Rhythm
    - 3011011 Ventricular Fibrillation
    - 3011013 Ventricular Tachycardia-Pulseless

## Achieved ROSC 
- Table : FACTPCRARRESTROSC
  - eArrest_12
    - 3012003  Yes, At Arrival at the ED
    - 3012005  Yes, Prior to Arrival at the ED
    - 3012007  Yes, Sustained for 20 consecutive minutes

## Gender 
- Table : PUB_PCREVENTS
  - ePatient_13
    - 9906003 Male
  For this we excluded no value and also "9906005"	Unknown (Unable to Determine)

## Not in Public Dataset
eAirways
eArrest_20
