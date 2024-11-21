# Proposal

## Team
* Erin Pryor
* Christine Voyer
* Zachary Merriam

## Story
The stakeholder is interested in the factors impacting outcomes for cardiac arrest events from the NEMSIS 2022 dataset. They shared a range of [factors of interest](https://docs.google.com/spreadsheets/d/1ngzGkesfDiiBaXVJNrkYQTTrmtxG0XbgUduKN8dILxM/edit?usp=sharing). Given this list shared with us, seek to create a database that allowed the stakeholder and future students to more easily explore the NEMSIS data.

In addition to creating a database useful for ongoing research, we are attempting to "replicate" the work described [referenced study](docs/research_articles/Summary_Differences_OHCA_Urban_rural.md) such as modeling the relationship between urbanicity/rurality and survivability. We say "replicate" because we are working with 2022 data and the study analyzes 2018 data. In addition, the published study does not explain their filtering criteria at a level of detail that makes it possible to know if we are exactly replicating their filtering. Instead, based on their explanation in the study methods, we are applying those descriptions of characteristics that they filtered on to attempt to find the necessary filtering criteria in the NEMSIS dataset.

## Approach
This project uses the 2022 public research dataset of national EMS records from [NEMSIS](https://nemsis.org/).  

We are working on this project in 3 major parts:
  1. Create a reproducible queryable SQLite database from the zip drive that NEMSIS provides.
  2. Query this data set into a usable and manipulatable dataframe includes the data that is needed for analysis. 
  3. Generate and use a python script that replicates the imputation of the [binary outcome attribute](docs/research_articles/DevelopmentofaBinaryEnd-of-EventOutcome.pdf).
  4. Compare the statistical differences between survivability of urban and rural cardiac cases while accounting for other features of the population including but not limited to gender and medicine administered.

### Building on Previous work   
We originally believed we could use the work previously done by Aaron Fin however their repo was VERY tailored to their project making us reevaluate what data looks like. Attempts to use the outputs of this repository were part of the inspiration for building a more [comprehensive database](data-processing.md). We hope the legacy of this project is that the stakeholder and future student teams can more readily explore the NEMSIS data. 

We expect our analysis, particularly when discussed in conjunction with the work of the other 911 Team who may find alternative routes to filtering the data, to offer insights into the replicability of the referenced study. 


