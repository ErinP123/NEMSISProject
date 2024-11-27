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

## Making the Pickle File
In order to replicate the analysis conducted in the referenced study of the 2018 NEMSIS data, we made a pickle file with the necessary data features and cases. To identify the essential filtering criteria to make the pickle file we used the [Nemesis Data Dictionary](https://nemsis.org/media/nemsis_v3/release-3.5.1/DataDictionary/PDFHTML/EMSDEMSTATE/NEMSISDataDictionary.pdf). It was necessary to infer from the methods described in the paper to filter relevant cardiac arrest cases from the full dataset. See our explanation of the filtering below. 

### Pediatric Cases
We filtered out pediatric cases 
- Table: ComputedElements 
  - 'ageinyear'>18
  
### EMS Response Time 
We were only looking at a response time of less than an hour
- Table: ComputedElements
  - EMSSceneResponseTimeMin < 60

### Injury Report
We excluded traumatic injury 
- Table: PUB_PCREVENTS
    - eArrest_02
        - exclude code 3002015

### Not a 911 Scene/Required Transport
We included the following codes 
- Table: PUB_PCREVENTS
    - eDisposition_12
        - 4212033 - Transported by EMS

### Was CPR Attempted? 
We only incuded cases where CPR was attempted 
- Table : FACTPCRARRESTRESUSCITATION
    - eArrest_03
        - 3003001
        - 3003003
        - 3003005
