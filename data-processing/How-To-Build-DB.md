# How to go from corrupted zip to sqlite database
The following all occur in the data-processing directory.
[Edit all files and directions accordingly if we move this out of this sub directory]

## 1. Import zip
Put the corrupted zip from NEMSIS (ASCII 2022.zip 18.02GB) in the data/raw subdirectory.

Note on Extensibility - this all should work with other years of data as long as the table file names haven't changed, just need to update the zip file year names in the makefile and any other files that have changed.

## 2. Uncorrupt and Unzip
```
    make
```

In the terminal, in the data-processing directory, type make. This should produce an uncorrupted zip in the repaired folder and unpack the .txt files into an interim folder. This takes a few minutes. 

Storage requirements:
- ASCII 2022_repaired.zip 18.02GB
- Interim data (.txt files) 174.47GB Total

## 3. Convert to CSV
```
    make csvs
```

This takes a few minutes per conversion.

Storage requirements:
- csv files 237.9GB Total

Note on Reducibility/Extensibility - We aimed to keep a significant portion of the data based on the fields that the stakeholder expressed interest in. A smaller scope is easily acheived by reducing the list of target_tables in the makefile and making parallel edits in the make_DB.sh file in data-processing/src folder. Similarly, you can include more tables. Add those table names to the target list in the Makefile and add the additional code to the make_DB.sh file.

## 4. Import CSV's to SQL DB
cd into the src folder and run ./make_DB.sh from terminal... 

Trying to get this make command to work... 
```
    make database
```

Storage requirements:
- NEMSIS2022.db file is 125.05 GB

# How to add tables
As noted, you can modify the code to build a smaller or larger database. If you have built your database and find that you need additional tables from the available .txt files, you can add those. Follow the directions below:

## 1. Convert from txt to csv
The table you want to add must be part of the public dataset and one of the .txt files that was unpacked. If not, you can not proceed.

With data-processing as your working directory:

```
    make ./data/csv/TABLE_NAME.csv  
```

Repeat for as many tables as you would like to add. Timing will depend on the table size.

## 2. Set permissions
To import the csv into the the database, the permissions have to be opened. You can do that running this code while the project folder is the working directory. This will make sure all the csv files have adequate permission settings.

```
    chmod -R a+x data-processing/data/csv/
```

## 3. Import csv
Make the csv folder your working directory.

``` 
    sqlite3 NEMSIS2022.db  
    .mode csv  
    .separator "|"  
    .import ./TABLE_NAME.csv TABLE_NAME  
```

The amount of time that this takes depends on the table size.

## 4. Confirm import
While in sqlite3>:

```
    .schema computed  
```