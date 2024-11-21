## Filtering Methodology

This database is built using 17 tables (targeted tables in the make file)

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

## Making the Pickle File
To make the pickle file of stakeholder interests we used the [Nemesis Data Dictionary](https://nemsis.org/media/nemsis_v3/release-3.5.1/DataDictionary/PDFHTML/EMSDEMSTATE/NEMSISDataDictionary.pdf) to filter relevant cardiac arrest cases from these tables. We invluded this list of 17 tables as they mapped on what our stakeholder (Dr Chu) had expressed interest in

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
        - 4212013
        - 4212017
        - 4212023
        - 4212031
        - 4212033

### Was CPR Attempted? 
We only incuded cases where CPR was attempted 
- Table : FACTPCRARRESTRESUSCITATION
    - eArrest_03
        - 3003001
        - 3003003
        - 3003005



