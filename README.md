# 911 Data

### Team Includes:
Erin Pryor, Zachary Merriam, Christine Voyer

### Data Source:
[NEMSIS](https://nemsis.org/)  
NEMSIS is the National Emergency Medical Services Information System. 
It is a public repository for Emergency Medical Services (EMS) data from the USA. 
>NEMSIS is a collaborative system used to improve prehospital patient care through the standardization, aggregation, and utilization of point-of-care EMS data at a local, state, and national level. 

The 2022 NEMSIS dataset was retrieved [here](https://nemsis.org/using-ems-data/request-research-data/) from the national database.  You must request the research dataset through the [NEMSIS Help Desk](https://nemsis.atlassian.net/servicedesk/customer/portals).

To reproduce this work, you must also request the desired dataset filename: "ASCII 2022.zip", but be forewarned that the dataset is huge (16.78 GB zipped, 162 GB unzipped). For initial Exploratory Data Analysis (EDA), we used Aaron Finh's Makefile and pre-processing methods as the file you get from the NEMSIS national database is corrupted. His [repo](https://github.com/ds5500/project-aaronfihn) produced a single pickle file (data/events_renamed.pickle), which is the dataset we have been experimenting with for the initial [EDA](data-analysis\eda.md) we completed below: 

**Initial EDA - Urbanization Level vs. CPR Care**

<img src="data-analysis/figs/fig1.png" width=750>


We used a revised pickle file with additional data to meet stakeholder needs for the rest of the project.
  
### [Project Purpose](docs/draft.md)
We seek to replicate the data analysis conducted in the [referenced study](https://www.tandfonline.com/doi/full/10.1080/10903127.2021.2018076) but with a more recent dataset (2022 vs 2018).  This analysis primarily aimed to describe treatment patterns and the odds of a favorable patient outcome (e.g., return of spontaneous circulation (ROSC) or being presumptively alive at the end of the incident) among rural OHCA patients in the U.S. by comparing the difference in outcomes between rural and non-rural settings cardiac arrest patients. 

We further seek to incorporate additional features of interest to the project stakeholders, including 
- Epinephrine usage.
- Add more - ######

### Project Steps
1. [Request Data](https://nemsis.org/using-ems-data/request-research-data/)

   We worked with the 2022 dataset. You are welcome to request the data but be warned it can take up to 2 weeks to receive. We requested "ASCII 2022.zip" and used the "Roux Institute- Northeastern" as our stakeholder with the justification that it was going to be used as a graduate-level research project. 

2. Data Processing  
   #### Aaron Finh's Repo:
   As previously stated, we initially worked with the data output from [Aaron Fihn's Repo](https://github.com/ds5500/project-aaronfihn) for proof of concept. After putting the "ASCII 2022.zip" file into his data/raw folder to get a usable pickle file, you can use his Makefile (use ```make```) to uncorrupt and unzip it.
   
   #### Our Repo
   Aaron Finh's dataset did an excellent job at uncorrupting the files and demonstrating how to produce a working file, so we set up our data-processing Makefile similarly. However, as the criteria for his project are different than ours, we needed to include more tables and more features to meet the needs of the stakeholders. For our [Makefile](data-processing\Makefile), after cleaning the data, we also built a sqlite database with the additional tables needed. 

   - To begin data cleaning on our repo, we manually uploaded a copy of "ASCII 2022.zip" into the folder data-processing\data\raw.
   
   - For this Data Processing section, you will need to cd into data-processing

   - To perform the following steps, use the command ```make```:
   
      - uncorrupt the zipped file and extract the text files
      - For Pub_PCRevents.txt and ComputedElements.txt, replace '~|~' delimiters with ','
   
   - To convert all the txt files to csv, use:

      ```
      make csvs
      ```

   - Finally, to create the SQL database (see [here](data-processing\How-To-Build-DB.md) for more details as needed), use:

      ```
      make database
      ```

   For further background and details on our data processing efforts, go [here](/data-processing.md).

3. Pickle File and End-of-Event Outcome Indicator

   Now that we cleaned and organized the data into an SQL database, we made the pickle file with the relevant EMS data through a series of queries in our database. Use the following to replicate pickle file creation:

      ```
      make data/merged_df.pkl
      ```
    
   Note: this was far more cumbersome than anticipated (even when we were warned). See [here](data-processing\filter_features.md) for the filtering criteria implemented with the SQL queries.

   In the original 2018 analysis, a binary end-of-event outcome indicator was implemented to indicate the secondary longer-term outcome of patients post cardiac event (presumptively alive or dead) as this data was largely absent from the original NEMSIS dataset (see [here](outcome_indicator.md) for details).  To replicate this indicator in our dataset, we added an extra column called "end_of_event" to our pickle file. Use the following to replicate:

      ```
      make data/imputed_merged_df.pkl:
      ```
   
4. Data Analysis and Results Discussion
   To reproduce the results of this section, navigate to the ```data-analysis``` directory and use the command "make analysis" with the data-analysis [Makefile](data-analysis\Makefile)
   
   The data analysis component of this project replicates the methodology of the referenced 2018 study while incorporating the 2022 dataset and additional features of interest to stakeholders. Below are the key analyses performed:
   
   - **Urbanicity and Response Times**

      **Method:**

      Using two-sided t-test sourced from pre-authored Python libraries, we compared the mean age and EMS response times between rural and urban/suburban settings.

      **Results:**    
      Mean Response Time:

      Rural: X.X minutes

      Urban/Suburban: X.X minutes

      p-value: < X.XXX

      **Finding:**

      Rural settings were associated with significantly longer EMS response times compared to urban/suburban settings, replicating a key finding from the 2018 study.



   - **Epinephrine Administration**
      
      **Method:**
      
      A chi-square test was conducted to assess the relationship between urbanicity and epinephrine administration.
      
      **Results:**

      Epinephrine Administration (Chi-Square Results):

      - Chi-Square Stat: X.XX
      
      - p-value: 0.XXXX
      
      **Finding:**

      Rural settings demonstrated lower odds of epinephrine administration compared to urban/suburban settings.

      **CPR Prior to EMS Arrival:**

      **Method:**

      A chi-square test was performed to assess whether CPR was administered by bystanders before EMS arrival across rural and urban/suburban settings. For this analysis, only incidents classified as "CPR performed prior to EMS arrival" were considered.

      **Results:**

      CPR Administration Prior to EMS Arrival (Chi-Square Results):

      Rural: XX.X%
      Urban/Suburban: XX.X%
      Chi-Square Stat: X.XX
      p-value: X.XX
      
      **Finding:**

      The rates of CPR performed prior to EMS arrival were similar across rural and urban/suburban settings, with no statistically significant difference observed.



      - **Gender and Outcomes**

      **Method:**
      
      Using chi-square tests, gender differences in patient outcomes were explored. For this analysis, the "Assigned Male at Birth" code was primarily utilized.

      **Results:**

      Gender Differences (Chi-Square Results):

      Chi-Square Stat: X.XX

      p-value: 0.XXXX

      **Finding:**
      Rural settings exhibited statistically significant differences in outcomes by gender compared to urban areas?


   - **Binary Outcome (Presumed Alive or ROSC)**

      **Method**:

      Similar to the original study, binary logistic regression was used to predict favorable outcomes (e.g., ROSC or presumed alive at the end of the event) based on urbanicity and other factors.
      The statsmodels library was used to perform logistic regression, adjusting for covariates such as age, response time, and advanced life support.

      **Results:**

      Odds of ROSC (Adjusted Logistic Regression):

      Rural Odds Ratio (OR): 0.XX
      Confidence Interval (CI): 0.XX-0.XX
      p-value: < 0.0XX

      Urban Odds Ration (OR): 0.XX
      Confidence Interval (CI): 0.XX-0.XX
      p-value: < 0.0XX

      **Finding:**
      Patients in rural settings had significantly lower odds of achieving ROSC compared to those in urban settings, even after adjusting for confounding factors.


4. [Project Proposal](docs/draft.md)  
5. Project Presentation  
   To Do


## Acknowledgements

### Notes on Collaboration
Conversations about the dataset and essential features with the project stakeholders and the other student team have been critical.

The following sources were used: