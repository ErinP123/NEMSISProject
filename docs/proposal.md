# Proposal

## Story

We are exloring the statistical differences and model the relationship between urbanicity/rurality and survivability amongst other factors, using the [referenced study](docs/Summary_Differences_OHCA_Urban_rural.md) as a guideline.  Originally we were looking at what the data may tell us, but after speaking with the stakeholder we are exploring use of medicine on survival rates as a key factor. 

## Approach
This project uses the 2022 public research dataset of national EMS records from [NEMSIS](https://nemsis.org/)  We do not expect to duplicate this exactly as some data is proprietary and is encoded in the data and is not mineable with the time and resources we have access to, which is currently our major hurdle in working in such a data set. 

We are working on this project in 3 major parts:
  1. Create a reproducible quereyable data base from the unweildy data set that NEMIS provides.
  2. Querey this data set into a usable and manipulatable data frame includes the data that is needed for analysis. 
  3. Compare the statistical differences between survivability of urban and rural cardiac cases while including other subsets of the population including but not limited to gender and medicine administered.
   
We originally believed we could use the work previously done by Aaron Fin however their repo was VERY tailored to their project making us reevaluate what data looks like. We think Possibly making a database as their are so many tables where we need specific data from each would be the path of action here. 

If time allows we would like to explore using the data as it was recieved and also manipulate it with imputation as that was a method described in the paper we are using as guidance. 

We hope the legacy of this project, if nothing else, is to build on Aaron's method of uncorrupting the data and making a workable database. We understand our analysis maybe preliminary and basic, but may shed some light on what features and variables a future project would want to expand on. 
   


