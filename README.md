# 911 Data

### Team Includes:
Erin Pryor, Zach Merriam, Christine Voyer

### Data Source:
[NEMSIS](https://nemsis.org/)  
NEMSIS is the National Emergency Medical Services Information System. 
It is a public repository for Emergency Medical Services (EMS) data from across the USA. 
>NEMSIS is a collaborative system used to improve prehospital patient care through the standardization, aggregation, and utilization of point of care EMS data at a local, state, and national level. 

The 2022 NEMSIS dataset was retrieved [here](https://nemsis.org/using-ems-data/request-research-data/) from the national database.  You must request the research dataset through the [NEMSIS Help Desk](https://nemsis.atlassian.net/servicedesk/customer/portals).

To reproduce this work, you will also need to request the desired data set filename: "ASCII 2022.zip", but be forewarned that the datset is incredibly large (16.78 GB zipped, 162 GB unzipped). For initial Exploratory Data Analysis (EDA), we used Aaron Finh's Makefile and pre processing algorithms as the file you get from the government is corrupted. His [repo](https://github.com/ds5500/project-aaronfihn) produced a single pickle file (data/events_renamed.pickle) which is the set we've been experimenting with for the purpose of the initial [EDA](data-analysis\eda.md) we completed in our repo. However, this is not the data we expect to be working with for the completion of this project. 
  
### [Project Purpose](docs/draft.md)
We seek to replicate the data analysis conducted in the [referenced study](https://www.tandfonline.com/doi/full/10.1080/10903127.2021.2018076), but with more recent data (2022 vs 2018).  This analysis primarily aimed to describe treatment patterns and the odds of a favorable patient outcome (e.g., return of spontaneous circulation (ROSC) or being presumptively alive at the end of the incident) among rural OHCA patients in the U.S. by comparing the difference in outcomes between rural and non-rural settings cardiac arrest patients. We further seek to incorporate additional features of interest to the project stakeholders, including Epinephrine usage. 

### Project Steps and Progress
1. [Request Data](https://nemsis.org/using-ems-data/request-research-data/)

   We are working with 2022 dataset. You are welcome to request the data, which can take up to 2 weeks to get access to. We requested "ASCII 2022.zip" and used the "Roux Institute- Northeastern" as our stakeholder while explaining it was going to be used as a graduate level research project. 

2. Data Cleaning   
   We initally worked with the data output from [Aaron Fihn's Repo](https://github.com/ds5500/project-aaronfihn)
   After putting the file "ASCII 2022.zip" into his data/raw folder to get a usable pickle file you can use his Makefile (command ```make```) to uncorrupt and unzip it.
   
   Aaron Fin's data set did an excellent job at uncorrupting the files and demonstrating how to produce a working file, however his criteria for his project is far different than this one and ours needs to include more tables and more features. 
   
   Our [Makefile](data-processing\Makefile) , we are attempting to build a sqlite database with the additional tables needed. More on our ongoing data processing efforts [here](/data-processing.md).

3. [Exploratory Data Analysis](/eda.md)  
   Once we have the data we need to move forward in this project we plan on making a data frame from a series of queries in our data base.  This has been far more cumbersome than previously anticipated (even if we were warned). Once we are able to produce a dataframe with key components of our analysis, we added an extra column called "'end_of_event'
   
    we will be able to run two sided t-tests using pre-authored python libraries. 
5. [Project Proposal](docs/draft.md)  
6. Project Presentation  
   To Do

### Notes on Collaboration
Conversations about the dataset as well as essential features with the project stakeholders as well as the other student team have been critical.
