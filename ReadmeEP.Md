## Nemsis 911 Data

We are working with the NEMSIS data set to investigate different factors in 911 Call times based on Urbanicty. 

## Table Of Contents

- [How to Use This Repo](#how-to-use-this-repo)
  - [Working with the Data](#working-with-the-data)
    - [Get Data](#get-data)
    - [Make Database](#make-database)
    - [Make Data Frame](#make-data-frame)
  - [Analysis](#analysis)
    - [Reproduce Analysis](#reproduce-analyis)
- [Final Analysis](#final-analysis)
- [Contributors](#contributors)
 

## How to Use This Repo
### Working with the Data
Working with this data set has posed serious challenges, many of which we tried to mitgate using these steps. Many of these are build off Aaron Fihns initial attempt at cleaning these zip files and built off his initial repository
#### Get Data 

The 2022 NEMSIS dataset was retrieved [here](https://nemsis.org/using-ems-data/request-research-data/) from the national database.  You must request the research dataset through the [NEMSIS Help Desk](https://nemsis.atlassian.net/servicedesk/customer/portals).

To reproduce this work, you must also request the desired dataset filename: "ASCII 2022.zip", but be forewarned that the dataset is huge (16.78 GB zipped, 162 GB unzipped). 

Once this zip file is acquired place it in  './data-processing/data/raw/'

#### Make Database

Once you have the zip in the correct folder make the database. 
Directions for this can be found [here](/data-processing/How-To-Build-DB.md)

Note: This makes a 126GB SQLite database and takes significant time. 

You will have to be in the data-processing folder of this repo for these directions to work. 

You can find more on our logic and what the code is doing [here](/data-processing/data-processing.md)

#### Make Data Frame

Once you have the database you can now query it based on critera of interest using SQLite3 syntax. If you would like to make the frame we used for this analysis you can reprduce that pickle file using 

```
make frame
```

This also takes ~1 hour but gives you a reasonbly sized (58MB) file. 

For more information on our filtering standards you can refer [here](data-processing/filter_features.md)

### Analysis

The data analysis component of this project replicates the methodology of the referenced 2018 study while incorporating the 2022 dataset and additional features of interest to stakeholders.This project uses a series of 2 sided t tests and chi square tests to test statistical differences in factors based on urbanicity of the 911 call.

#### Reproduce Analyis 
You can reproduce the tests run by using 
```
make analysis
```

## Final Analysis 

- **Urbanicity and Response Times**

    **Method:**

    Using two-sided t-test sourced from pre-authored Python libraries, we compared the mean age and EMS response times between rural and urban/suburban settings.

```
Average Time of response for Urban Areas 7.40 minutes
Average Age for Rural Areas 10.61 minutes
Time in min P Score 0.0000
```

Rural settings were associated with significantly longer EMS response times compared to urban/suburban settings, replicating a key finding from the 2018 study.


- **Epinephrine Administration**
      
    **Method:**
    A chi-square test was conducted to assess the relationship between urbanicity and epinephrine administration.


```


Chi-Square Test Results for Epinephrine Usage:

Contingency Table:
eMedications_03   False  True 
Urbanicity                    
Rural              9225   3486
Urban            103084  43241

Chi-Square Stat : 25.38
p-score: 0.0000

```
Add analyis but we reject the null hypothesis

- **Other Factors**
      

```
Chi-Square Test Results for CPR Prior to EMS Arrival:

Contingency Table:
eArrest_05  False  True 
Urbanicity              
Rural        5756   6955
Urban       71933  74392

Chi-Square Stat : 70.17
p-score : 0.0000

Chi-Square Test Results for Males:

Contingency Table:
ePatient_13  False  True 
Urbanicity               
Rural         4666   8045
Urban        53507  92818

Chi-Square Stat: 0.0944
p-score : 0.7586

Chi-Square Test Results For Having Achieved ROSC:

Contingency Table:
eArrest_12  False  True 
Urbanicity              
Rural        7148   5563
Urban       76837  69488

Chi-Square Stat : 64.9166
p-score: 0.0000
```

We reject the null hypothesis for all these (except makes theres the same amount in both Urbanicties.)


## Contributors
*The Roux Institute at Northeastern University, DS5110 Fall 2024 Class:*<br>
[Erin Pryor](https://github.com/ErinP123) | [Christine Voyer](https://github.com/ChristineTwin) | [Zachary Merriam](https://github.com/zmerriam) With direct guidance from Professor Phillip Bogden