# Data-Processing

## Beginning
We started working from Afihn's repo which enabled us to uncorrupt and unzip the provided zip drive. His repo further processed two of the txt files (ComputedElements.txt, Pub_PCRevents.txt) into csvs using sed to replace the '~|~' with ',' to generatre csvs. His src code further processes those csvs to extract a subset of the data (both in terms of cases and features). This subset is joined and output as a pickle file. He further renames the features in that file and stores as pickle_renamed.

## Initial EDA
We initially thought that these pickle files provided adeqate data for our analysis. We did some visualizing to show that we now had data access.

## More Data Needed
After both 911 groups met with the stakeholder to discuss the project. One outcome of this conversation was a table with the features that stakeholder was interested in considering. Not all of these features were included in the current pickle file. This meeting further illuminated that not all of the features analyzed in the model article (see docs) were available in the pickle file. Through conversation with another 911 group, the idea of producing a sqlite database was floated. The other group was gracious enough to share their code for producing a database.

After revisiting the article, additional fields were determined to be needed. Additionally, the article works with an imputed field (presumed dead/alive) which is based on previous work (see docs folder) that uses additional fields to impute if the patient is alive or dead in cases where that outcome is missing. 

As a result of these considerations, we developed a more comprehensive list of tables and features that we wanted to have access to.  This group is attempting to generate the tools to make a reproducible sqlite database that includes all tables listed here:

## Building SQLite DB
### Converting .txt to .csv
We attempted an alternative method to the other 911 group to see if it might be faster and enable building a DB with a larger number of tables and fields included. In attempting to do this, we decided to use a shell script that imports csv's. Because unzipped files were text files with a multi-character delimiter, we used the code from Afihn's Makefile which converted .txt files to csv's in order to convert target tables to csv's. The sqlite .import doesn't handle multi-text delimiters.

[- ]  TO DO - redo txt to csv with pipe delimiter 
I think that using comma separators is an issue in the medication table (as Tristan suggested it might). When building the db I am getting additional unexpected columns. My guess is that multiple medications are included in a single field and separated by comma's. Need to re-run all of this and instead of comma convert from '~|~' to '|' (pipe separated).
(redoing this now 11/17 3:37 so will also hopefully address the issue of missing table)

### Making and running shell script to import csv to table
[- ]  TO DO - Not working from Makefile
I had to run this from terminal and could not get a makefile command to work.

[- ]  TO DO - This is where I am at right now 11/17 3:30pm
[- ]  TO DO - Fix FACTPCRALCOHOLDRUGUSEINDICATOR.csv
Had the wrong filepath in the script so didn't load as a table.
When re run with new delimiter should work

[- ]  TO DO - make script to add tables 
This will help with task above

[- ]  TO DO - Attribution
I think I have read the entire internet. Find the critical elements that guided me beyond conversations with other group and the 


## Extension and Reproduction
In addition, the hope is that with small adjustments to the Makefule and shell script file that this work is easily modifiable. An important note is that converting the .txt files to .csv's is time consuming as is building the sqlite database. Choosing fewer tables could reduce that