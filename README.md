## NEMSIS 911 Project README

## Table Of Contents

- [About NEMSIS Dataset](#about-nemsis-dataset)
- [Project Purpose](#project-purpose)
- [How to Use This Repo](#how-to-use-this-repo)
- [Data Processing](#data-processing)
    - [Get Data](#get-data)
    - [Make Database](#make-database)
    - [Filter Data](#filter-data)
- [Data Analysis](#data-analysis)
    - [Reproduce Analysis](#reproduce-analysis)
- [Findings](#findings)
- Further Discussion
- [Contributors](#contributors)
- Attribution

## About NEMSIS Dataset
[NEMSIS](https://nemsis.org/)  
NEMSIS is the National Emergency Medical Services Information System. 
It is a public repository for Emergency Medical Services (EMS) data from the USA. 
>NEMSIS is a collaborative system used to improve prehospital patient care through the standardization, aggregation, and utilization of point-of-care EMS data at local, state, and national levels. 

## Project Purpose
We seek to replicate the data analysis conducted in the [referenced study](https://www.tandfonline.com/doi/full/10.1080/10903127.2021.2018076) but with a more recent dataset (2022 vs 2018).  This analysis primarily aimed to describe treatment patterns and the odds of a favorable patient outcome (e.g., return of spontaneous circulation (ROSC) or being presumptively alive at the end of the incident) among rural OHCA patients in the U.S. by comparing the difference in outcomes between rural and non-rural settings cardiac arrest patients. In this analysis, we will also be investigating different factors in 911 Call times based on Urbanicty, including:
- Epinephrine Usage
- CPR Administered Before EMS Arrival
- Gender
- ROSC Achievement Rate
- Longer-Term End-of-Event Outcome (Presumptively Alive or Dead)

## How to Use This Repo
Working with this dataset has posed serious challenges, many of which we tried to mitigate using these steps. Because of the complexity of the work, this repository is divided into two main directories. There is a data-processing directory and a data-analysis directory. In addition, the docs directory includes some background research resources.  

## Data Processing
If you are interested in working with NEMSIS data for a different research question, once you have the data, you can use the guidelines included in this repo to produced a tailored NEMSIS database. You can find more on our data-processing logic and what the code is doing [here](data-processing.md). It all starts with getting the data.

### Get Data 
The 2022 NEMSIS dataset was retrieved [here](https://nemsis.org/using-ems-data/request-research-data/) from the national database.  You must request the research dataset, "ASCII 2022.zip", through the [NEMSIS Help Desk](https://nemsis.atlassian.net/servicedesk/customer/portals), but be forewarned that the dataset is large (16.78 GB zipped, 162 GB unzipped). 

### Make Database
Once the NEMSIS zip file is acquired, place it in  './data-processing/data/raw/'. Once you have the zip in the correct folder, make the database. Directions for this can be found [here](/data-processing/How-To-Build-DB.md).You will have to be in the data-processing folder of this repo for these directions to work. 

**Note:** This makes a 126GB SQLite database and takes significant time. 

### Filter Data
Once you have the database, you can query it based on criteria of interest using SQLite3 syntax. If you would like to work with the same cases that we selected for our analysis, go to root directory, project-ErinP123, and reproduce that pickle file using: 

```
make pickle
```

This also takes ~1 hour but gives you a reasonably sized (58MB) file. To produced the reduced set of cases, the code is querying the data based on criteria from the [referenced study](https://www.tandfonline.com/doi/full/10.1080/10903127.2021.2018076). The list of features being extracted is based on features needed to conduct the analysis from the [referenced study](https://www.tandfonline.com/doi/full/10.1080/10903127.2021.2018076). In addition, we retained any features needed to generate the end of life outcome based on [this study](https://doi.org/10.1080/10903127.2024.2389551) (used by the reference study to generate their secondary outcome for analysis). 

For more information on our filtering standards, refer to them [here](data-processing/filter_features.md).

## Data Analysis
The data analysis component of this project replicates the methodology of the referenced 2018 study while incorporating the 2022 dataset and additional features of interest to stakeholders. This project uses a series of 2 sided t-tests and chi-square tests to test statistical differences in factors based on the urbanicity of the 911 call.

You will have to be in the data-analysis folder of this repo for these directions to work. 

### Reproduce Analysis 
You can reproduce the tests run by using: 
```
make analysis
```

## Findings

### Number of cases
Our filtering resulted in ... cases compared to ... cases in the 2018 study. 

- **Urbanicity and Response Times**

    **Method:**

    Using a two-sided t-test sourced from pre-authored Python libraries, we compared the mean age and EMS response times between rural and urban/suburban settings.

```
Average Time of response for Urban Areas: 7.40 minutes
Average Age for Rural Areas: 10.61 minutes
Time in min P Score: 0.0000
```

Rural settings were associated with significantly longer EMS response times than urban/suburban settings, replicating a key finding from the 2018 study.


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

Chi-Square Stat: 25.38
p-score: 0.0000

```
Just as in the 2018 study, patients in rural settings were less likely to receive epinephrine treatment.

- **Other Factors**
      

```
Chi-Square Test Results for CPR Prior to EMS Arrival:

Contingency Table:
eArrest_05  False  True 
Urbanicity              
Rural        5756   6955
Urban       71933  74392

Chi-Square Stat: 70.17
p-score: 0.0000
```

This factor differs from the results in the 2018 study. In that study, there was no significant difference in this factor. We need to further verify that our filtering criteria align with the criteria used in the 2018 study. 


```
Chi-Square Test Results for Males:

Contingency Table:
ePatient_13  False  True 
Urbanicity               
Rural         4666   8045
Urban        53507  92818

Chi-Square Stat: 0.0944
p-score: 0.7586

```
The lack of significance in this proportion between the settings matches the results of the 2018 study.

```
Chi-Square Test Results For Having Achieved ROSC:

Contingency Table:
eArrest_12  False  True 
Urbanicity              
Rural        7148   5563
Urban       76837  69488

Chi-Square Stat: 64.9166
p-score: 0.0000
```

The significance of the differences in proportion that achieved ROSC in rural versus urban settings matches the 2018 study, but the percent of patients that receive ROSC in both settings is higher that the study found. This is further evidence that we should confirm our filtering criteria to more confidently compare our results to the 2018 study results.


### Data Issues 

- Ep dropped about 2.5% (2.46) of all epiniphrine users as their dosage wasn't convertable
- after conversions the data is 

## TO DO - Further Discussion 
### Comments on Reproducibility
It is very challenging to determine the exact query used in the study based on the way it is described in the article (for example, cases involving trauma/injury need to be filtered out and many features in the database contain codes that might indicate trauma/injury). The determination of filtering criteria has proven to be one of the most challenging aspects of this project even with correspondence with the article authors and conversations with the project stakeholders.

Find some contrasting cases/share the example of the end of event outcome article and the article that was able to test that protocol because they had code to work with...

### Comments on value of content expertise and need for background knowledge building
Worth discussing the importance of having content experts and/or digging in and exploring the research base to help understand what results make sense. 

## Contributors
*The Roux Institute at Northeastern University, DS5110 Fall 2024 Class:*<br>
[Erin Pryor](https://github.com/ErinP123) | [Christine Voyer](https://github.com/ChristineTwin) | [Zachary Merriam](https://github.com/zmerriam) With direct guidance from Professor Phillip Bogden

## Attribution

See our list of many Attributions [here](docs/attributions.md)
