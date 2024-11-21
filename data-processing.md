# Data-Processing

This is an explanation of our efforts, challenges, and progress. Instructions for how to build the database are in [How to Build](./data-processing/How-To-Build-DB.md)

## Beginning
We started working from Afihn's repo which enabled us to uncorrupt and unzip the provided zip file. His repo further processed two of the txt files (ComputedElements.txt, Pub_PCRevents.txt) into csvs using sed to replace the '~|~' with ',' to generatre csvs. His src code further processes those csvs to extract a subset of the data (both in terms of cases and features). This subset is joined and output as a pickle file. He further renames the features in that file and stores as pickle_renamed.

## Initial EDA
We initially thought that these pickle files provided adeqate data for our analysis. We did some visualizing to show that we now had data access.

## More Data Needed
After both 911 groups met with the stakeholder to discuss the project, it was determined that more data was needed than what was in the pickle files. One outcome of this conversation was a table with the features that the stakeholder was interested in considering in analysis. This meeting further illuminated that not all of the features analyzed in the model article (see docs) were available in the pickle file. Through conversation with another 911 group, the idea of producing a sqlite database was floated.

After revisiting the article, additional fields were determined to be needed. The article also builds on othe rpast work imputing presumed dead/alive (see docs folder for this additional article). Imputing dead/alive requires including more features/tables in the database. 

As a result of these considerations, we developed a more comprehensive list of tables and features that we wanted to have access to in our database.  This group is attempting to generate the tools to make a reproducible sqlite database that includes all tables listed [here](https://docs.google.com/spreadsheets/d/1nzahS3RF3PdqajAS3t5vdm4B6fu-Wwh63DNeOy2JBUg/edit?usp=sharing).

### Important Note
Some critical data is still missing. Firstly, the article includes eAirways related features in the analysis, but we could not find this data. Ben Darby (on the other 911 team) reached out to the NEMSIS administrator and determined that this is not included in the public dataset. 

In addition, the article filters the cases to only include cases where just 1 ambulance responds. This is to avoid double counting the same patient (the NEMSIS dataset is event-based and not patient-based). We think that the critical feature for filtering out these cases is eResponse_03 but we could not locate this feature in the documentation. We are currently assuming that it is not in the public dataset.

## Building SQLite DB
### Converting .txt to .csv
We attempted an alternative method to the other 911 group to see if it might be faster and enable building a DB with a larger number of tables and fields included. In attempting to do this, we decided to use a shell script that imports csv's. Because the unzipped files were text files with a multi-character delimiter, we built on the code from Afihn's Makefile which converted .txt files to csv's in order to convert target tables to csv's with a | delimiter. The sqlite .import doesn't handle multi-text delimiters. Using a ',' delimiter created other issues since some fiels contain ,'s in the field.

### Making and running shell script to import csv to table
We have a shell script file in project-ErinP123/data-processing/src/make_DB.sh
This script creates a sqlite database from the converted csv's. To choose different tables, modify this code and ensure that you have the required csv's. This takes quite some time, even though our hope was that importing csv's would be quicker than a python script. We are still research ways to optimize this step.

## Extension and Reproduction
In addition, the hope is that with small adjustments to the Makefile and shell script file that this work is easily modifiable (can include more tables, fewer tables, or be run for different years of NEMSIS data).

## To Do List
Some of this will be done for this project and some will be ways other's can build on this work.
- [x]  TO DO - redo txt to csv with pipe delimiter 
I think that using comma separators is an issue in the medication table (as Tristan suggested it might). When building the db I am getting additional unexpected columns. My guess is that multiple medications are included in a single field and separated by comma's. Need to re-run all of this and instead of comma convert from '~|~' to '|' (pipe separated).
(redoing this now 11/17 3:37 so will also hopefully address the issue of missing table)
- [ ]  TO DO - I could not get this to make the database in a different directory than where the csv's were. it's probably something dumb.
- [ ]  TO DO - Shell script Not working from Makefile
I had to run this from terminal and could not get a makefile command to work. It does seem to work when you run it from the terminal. follow directions in how-to-build 
- [x] TO DO - add .schema 'tablename' after each import in the shell script
- [x]  TO DO - Fix FACTPCRALCOHOLDRUGUSEINDICATOR.csv
- [x]  TO DO - Add FACTPCRARRESTRHYTHMDESTINATION.csv and .import to DB for missing eArrest_17
Had the wrong filepath in the script so didn't load as a table.
- [ ]  TO DO - make script to easily add tables to a built database
- [ ]  TO DO - clean up table names to take out " ' " - this requires changing the query scripts as well
- [ ] TO DO - trim spaces from attributes to ensure that there are no spaces and that Queries don't need to include wildcard indicators
- [ ]  TO DO - Attribution
I think I have read the entire internet. Find the critical elements that guided me beyond conversations with other group and the... make attribution md file with the helpful resources used? 
- [ ]  TO DO - Optimization
Research ways to optimize the slow steps - making csv's and building the db... found some things about doing this faster but didn't understand them so didn't use them yet. Seems like PRAGMA statements? https://sqlite.org/forum/info/a48a944442d5ed5a. https://avi.im/blag/2021/fast-sqlite-inserts/
