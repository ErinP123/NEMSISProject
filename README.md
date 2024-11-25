# 911 Data

### Team Includes:
Erin Pryor, Zachary Merriam, Christine Voyer

### Data Source:
[NEMSIS](https://nemsis.org/)  
NEMSIS is the National Emergency Medical Services Information System. 
It is a public repository for Emergency Medical Services (EMS) data from across the USA. 
>NEMSIS is a collaborative system used to improve prehospital patient care through the standardization, aggregation, and utilization of point of care EMS data at a local, state, and national level. 

The 2022 NEMSIS dataset was retrieved [here](https://nemsis.org/using-ems-data/request-research-data/) from the national database.  You must request the research dataset through the [NEMSIS Help Desk](https://nemsis.atlassian.net/servicedesk/customer/portals).

To reproduce this work, you will also need to request the desired dataset filename: "ASCII 2022.zip", but be forewarned that the datset is incredibly large (16.78 GB zipped, 162 GB unzipped). For initial Exploratory Data Analysis (EDA), we used Aaron Finh's Makefile and pre-processing methods as the file you get from the NEMSIS national database is corrupted. His [repo](https://github.com/ds5500/project-aaronfihn) produced a single pickle file (data/events_renamed.pickle), which is the dataset we have been experimenting with for the purpose of the initial [EDA](data-analysis\eda.md) we completed below: 

**Initial EDA - Urbanization Level vs CPR Care**

<img src="data-analysis/figs/fig1.png" width=750>


For the rest of the project, we used a revised pickle file with additional data to meet stakeholder needs.
  
### [Project Purpose](docs/draft.md)
We seek to replicate the data analysis conducted in the [referenced study](https://www.tandfonline.com/doi/full/10.1080/10903127.2021.2018076), but with a more recent dataset (2022 vs 2018).  This analysis primarily aimed to describe treatment patterns and the odds of a favorable patient outcome (e.g., return of spontaneous circulation (ROSC) or being presumptively alive at the end of the incident) among rural OHCA patients in the U.S. by comparing the difference in outcomes between rural and non-rural settings cardiac arrest patients. 

We further seek to incorporate additional features of interest to the project stakeholders, including 
- Epinephrine usage.
- Add more - ######

### Project Steps
1. [Request Data](https://nemsis.org/using-ems-data/request-research-data/)

   We worked with the 2022 dataset. You are welcome to request the data, but be warned it can take up to 2 weeks to receive. We requested "ASCII 2022.zip" and used the "Roux Institute- Northeastern" as our stakeholder with justification that it was going to be used as a graduate level research project. 

2. Data Processing  
   #### Aaron Finh's Repo:
   As previously stated, we initally worked with the data output from [Aaron Fihn's Repo](https://github.com/ds5500/project-aaronfihn) for proof of concept. After putting the file "ASCII 2022.zip" into his data/raw folder to get a usable pickle file you can use his Makefile (use ```make```) to uncorrupt and unzip it.
   
   #### Our Repo
   Aaron Finh's dataset did an excellent job at uncorrupting the files and demonstrating how to produce a working file, and so our Makefile was set up in a similar manner. However, as the criteria for his project is different than ours, we needed to include more tables and more features to meet the needs of the stakeholders. For our [Makefile](data-processing\Makefile), after the data was cleaned, we also built a sqlite database with the additional tables needed. 

   - To begin data cleaning on our repo, we manually uploaded a copy of "ASCII 2022.zip" into the folder data-processing\data\raw.
   
   - For this Data Cleaning section, you will need to cd into data-processing

   - To perform the following steps, use the command ```make```:
   
      - uncorrupt the zipped file and extract the text files with our Makefile, use:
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

3. Data Analysis

   Now that the data was cleaned and organized into a SQL database, we made the pickle file with the relevant EMS data through a series of queries in our database. While remaining in data-processing, use the following to replicate pickle file creation:

      ```
      make data/merged_df.pkl
      ```
    
   Note: this was far more cumbersome than previously anticipated (even if we were warned). See [here](data-processing\filter_features.md) for the filtering criteria implemented with the SQL queries.

   In the original 2018 analysis, a binary end-of-event outcome indicator was implemented to indicate the secondary longer-term outcome of patients post cardiac event (presumptively alive or dead) as this data was largely absent from the original NEMSIS dataset (see [here](outcome_indicator.md) for details).  To replicate this indicator in our dataset, we added an extra column called "end_of_event" to our pickle file. Use the following to replicate:

      ```
      make data/imputed_merged_df.pkl:
      ```
   
   we will be able to run two sided t-tests using pre-authored python libraries. 
4. [Project Proposal](docs/draft.md)  
5. Project Presentation  
   To Do


## Acknowledgements

### Notes on Collaboration
Conversations about the dataset as well as essential features with the project stakeholders as well as the other student team have been critical.

The following sources were used: