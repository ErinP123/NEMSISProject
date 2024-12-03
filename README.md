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
- [Attribution](#Attribution)
- [Contributors](#contributors)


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
If you are interested in working with NEMSIS data for a different research question, once you have the data, you can use the guidelines included in this repo to produced a tailored NEMSIS database. You can find more on our data-processing logic and what the code is doing [here](data-processing.md). 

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
Our filtering resulted in ... cases compared to ... cases in the 2018 study, however the 2018 study had about half as many results as the 2023 study (22.5 million in 2018 to 2023's 54 million)

- **Urbanicity and Response Times**

    **Method:**

    Using a two-sided t-test sourced from pre-authored Python libraries, we compared the mean age and EMS response times between rural and urban/suburban settings.

```
Average Time of response for Urban Areas 7.18 minutes
Average Age for Rural Areas 9.62 minutes
Time in min P Score 0.0000
```

Rural settings were associated with significantly longer EMS response times than urban/suburban settings, replicating a key finding from the 2018 study.


- **Epinephrine Administration**
      
    **Method:**
    The paper used a chi-square test to assess the relationship between urbanicity and epinephrine administration. We also used a proportional Z-test to see if there was a difference in the results. 


```
Epinephrine Use Rates by Urbanicity:
              sum  count    Percent
Urbanicity                         
Rural        3445   9213  37.392815
Urban       38781  95179  40.745332

Chi-Square Test Results:
Chi-Square Statistic: 39.05, p-value: 0.0000

Two-Sample Proportion Z-Test Results:
Z-Statistic: 6.26, p-value: 0.0000

```
Just as in the 2018 study, there is a statistically significant difference in whether or not Epinephrine was used on a patient, with rural patients getting it less. 
 

When Analyzing the dose amount we had to take a few liberties with the data consisting of excluding doses that were not standardizable and excluding outliers. This showed there was a slight difference in dosage levels although more testing would have to be done to prove that it was statistically significant. 

```
Average EpiDose for Urban Areas (mg): 2.21
Average EpiDose for Rural Areas(mg): 1.04
p-value for Dose Difference: 0.0524
```

Trying to decipher the paper we also ran a multivariable logisitc regression on whether ROSC was achieved. Since we were most interested in Epinephrine usage we ran it based on Urbanicity and found significant results

```
====================================================================================
                       coef    std err          z      P>|z|      [0.025      0.975]
------------------------------------------------------------------------------------
const               -0.3369      0.025    -13.329      0.000      -0.386      -0.287
Epi                 -0.2516      0.015    -17.127      0.000      -0.280      -0.223
Urbanicity_Urban     0.2983      0.026     11.543      0.000       0.248       0.349
====================================================================================
```

This shows that Urbanicity paired with epi usage (this is a binary Y/N recieved Epinephrine) was significantly important in whether a Patient achieved ROSC. 

- **Other Factors**
      

```
Chi-Square Test Results for CPR Prior to EMS Arrival:

Contingency Table(raw numbers):
Urbanicity  Rural  Urban
eArrest_05              
False        4003  40415
True         6121  55196

Contingency Table(Percents):
Urbanicity  Rural  Urban
eArrest_05              
False       39.54  42.27
True        60.46  57.73

Chi-Square Stat : 27.91
p-score : 0.0000
```

This factor differs from the results in the 2018 study. In that study, there was no significant difference in this factor. We need to further verify that our filtering criteria align with the criteria used in the 2018 study. 


```
Chi-Square Test Results for Males:

Contingency Table(raw numbers):
Urbanicity   Rural  Urban
ePatient_13              
False         3719  37352
True          6857  65433

Contingency Table(Percents):
Urbanicity   Rural  Urban
ePatient_13              
False        35.16  36.34
True         64.84  63.66

Chi-Square Stat: 5.6835
p-score : 0.0171
```
This factor differs from the results in the 2018 study. In that study, there was no significant difference in this factor.  
This is interesting and showcases inconsistencies as the proportions are very close and when you run a ChiSquare on the percentages and not raw numbers you do not get a siginifican difference. 

```
Chi-Square Test Results For Having Achieved ROSC:

Contingency Table(raw numbers):
Urbanicity  Rural  Urban
eArrest_12              
False        6584  55230
True         3992  47555

Contingency Table(Percents):
Urbanicity  Rural  Urban
eArrest_12              
False       62.25  53.73
True        37.75  46.27

Chi-Square Stat : 280.4382
p-score: 0.0000
```

The significance of the differences in proportion that achieved ROSC in rural versus urban settings matches the 2018 study, but the percent of patients that receive ROSC in both settings is higher that the study found. This is further evidence that we should confirm our filtering criteria to more confidently compare our results to the 2018 study results.


### Data Issues 

- Ep dropped about 2.5% (2.46) of all epiniphrine users as their dosage wasn't convertable
- After seeing dosages noticed there was one extreme outlier (this could have been a clerical error as I dont think anybody got 10000 mg of epinephrine)

## TO DO - Further Discussion 
### Comments on Reproducibility
It is very challenging to determine the exact query used in the study based on the way it is described in the article (for example, cases involving trauma/injury need to be filtered out and many features in the database contain codes that might indicate trauma/injury). The determination of filtering criteria has proven to be one of the most challenging aspects of this project even with correspondence with the article authors and conversations with the project stakeholders.

Find some contrasting cases/share the example of the end of event outcome article and the article that was able to test that protocol because they had code to work with...

### Comments on value of content expertise and need for background knowledge building
Worth discussing the importance of having content experts and/or digging in and exploring the research base to help understand what results make sense. 

## Attribution

See our list of many Attributions [here](docs/attributions.md)

## Contributors
*The Roux Institute at Northeastern University, DS5110 Fall 2024 Class:*<br>
[Erin Pryor](https://github.com/ErinP123) | [Christine Voyer](https://github.com/ChristineTwin) | [Zachary Merriam](https://github.com/zmerriam) With direct guidance from Professor Phillip Bogden


