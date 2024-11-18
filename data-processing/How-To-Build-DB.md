# How to go from corrupted zip to sqlite database
The following all occur in the data-processing directory.
[Edit all files and directions accordingly if we move this out of this sub directory]

## 1. Import zip
Put the corrupted zip from NEMSIS (ASCII 2022.zip 18.02GB) in the data/raw subdirectory.

Note on Extensibility - this all should work with other years of data as long as the table file names haven't changed, just need to update the zip file year names in the makefile and any other files that have changed.

## 2. Uncorrupt and Unzip
`
    make
`

In the terminal, in the data-processing directory, type make. This should produce an uncorrupted zip in the repaired folder and unpack the .txt files into an interim folder. This takes a few minutes. 

Storage requirements:
- ASCII 2022_repaired.zip 18.02GB
- Interim data (.txt files) 174.47GB Total

## 3. Convert to CSV
`
    make csvs
`

This takes a few minutes per conversion.

Storage requirements:
- csv files 237.9GB Total

Note on Reducibility - We aimed to keep a significant portion of the data based on the fields that the stakeholder expressed interest in. A smaller scope is easily acheived by reducing the list of target_tables in the makefile and making paralel eidts in the make_DB.sh file in data-processing/src folder.

## 4. Import CSV's to SQL DB
Note - Did I get the make command to work? If not the directions are to run ./make_DB.sh from terminal... waiting on latest csv conversion to try the make database command again

`
    make database
`

Storage requirements:
- NEMSIS2022.db file is 125.05 GB