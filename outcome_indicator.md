# Imputing Dead/Alive

## Purpose of outcome_indicator.py

According to the article, [Development of a Binary End-of-Event Outcome Indicator for the NEMSIS Public Release Research Dataset](https://doi.org/10.1080/10903127.2020.1794435), emergency department and hospital discharge statuses are available for less than 2% of events recorded in the National EMS Information System (NEMSIS) Public Release Research dataset.

To address this gap in the dataset, we worked on developing a script, [outcome_predictor.py](data-analysis/src/outcome_predictor.py),  that mimics the binary end-of-event outcome indicator imputation method that was used to indicate the secondary longer-term outcome of patients ("presumptively dead or alive") in the analysis completed per [Differences in Out-of-Hospital Cardiac Arrest Management and Outcomes across Urban  Suburban and Rural Settings](https://doi.org/10.1080/10903127.2021.2018076). Once developed, we would use it for the imputation of the NEMSIS 2022 dataset instead of the 2018 dataset.  The script processes other available emergency medical data in the dataset (identified via their elements and codes from the NEMSIS Data Dictionary) to impute a binary outcome variable (`binary_outcome`), identifying whether a patient was "presumptively alive" (`0`) or "presumptively dead" (`1`) after an event. The NEMSIS Elements and Codes criteria that were used for imputation, which were sourced from tables 1 and 2 of  [Development of a Binary End-of-Event Outcome Indicator for the NEMSIS Public Release Research Dataset](https://doi.org/10.1080/10903127.2020.1794435), are listed below:

### Table 1 - Presumptively Dead
<img src="outcome_indicator_md_pics/dead.png" width=750>


### Table 2 - Presumptively Alive
<img src="outcome_indicator_md_pics/alive.png" width=750>
---

## Method
In the paper, [Development of a Binary End-of-Event Outcome Indicator for the NEMSIS Public Release Research Dataset](https://doi.org/10.1080/10903127.2020.1794435), all of the data manipulations and calculations for the outcome indicator were performed in Stata Version 16.0. The Stata commands used for creating the binary end-of-event outcome indicator were included in Appendix A (supplemental material) and are also available from the authors as an annotated Stata “.do file.”

For this project, we attempted to create a Python script that would perform the same function.  Coding this script was challenging, as it required learning Stata code and implementing the analogous code in Python. The implemented code returned the following results. 

- 53.45% of the total were indicated as dead
- 31.57% as alive
- 14.98% as having conflicting results (indicated as both alive and dead)
```
    Chi-Square Test Results For End of Event:
    There were 18590 unresolved cases out of 124121 total cases, 14.98%

    Contingency Table(raw numbers):
    Urbanicity      Rural  Urban     All
    binary_outcome                      
    Alive            3069  36119   39188
    Dead             6476  59867   66343
    All              9545  95986  105531

    Contingency Table(Percents):
    Urbanicity      Rural  Urban    All
    binary_outcome                     
    Alive           32.15  37.63  37.13
    Dead            67.85  62.37  62.87

    Chi-Square Stat : 111.5372 
    p-score: 0.0000
```
This is not a bad starting place. In [Development of a Binary End-of-Event Outcome Indicator for the NEMSIS Public Release Research Dataset](https://doi.org/10.1080/10903127.2020.1794435) they found found about 10% of cardiac events to be indeterminable with a significant percentage having conflicting outcomes.

>The events with determinable outcomes appear
representative of the entire set of ground 9-1-1 initiated
scene responses that result in patient contact,
but end-of-event outcomes could not be determined
for some of the NEMSIS events—including 10.9% of
cardiac arrest events. The majority (77%) of the cardiac
arrest events without a determinable outcome
had conflicting dead and alive indicators. (Miller et al, 2021)

## Troubleshooting / Challenges

There are several potential reasons that could cause the script to be incorrect, which should be explored by the inheritors of this project (with the list below likely needing to be more comprehensive).  For example:
- Faulty logic or syntax in the script  
- Choice of imputation method for missing NEMSIS codes/data (per [Differences in Out-of-Hospital Cardiac Arrest Management and Outcomes across Urban, Suburban, and Rural Settings](https://www.tandfonline.com/doi/full/10.1080/10903127.2021.2018076), m = 25 imputations using multiple
imputation with chained equations to impute the missing variables was used and assessed)  The m = 25 imputations method was not used in this script and should be considered.
- Choice of method for dealing with conflicting indicator results (one method that was used in the "Dead or Alive"? article that we hadn't explored was to indicate them as -1 and drop them)

To perform the troubleshooting and improve the results, reference the following articles and reach out to their authors as needed:
- [Development of a Binary End-of-Event Outcome Indicator for the NEMSIS Public Release Research Dataset](https://doi.org/10.1080/10903127.2020.1794435)
- [“Dead or Alive?” Assessment of the Binary End-of-Event Outcome Indicator for the NEMSIS Public Research Dataset](https://doi.org/10.1080/10903127.2024.2389551)

We found Mary E Helander (she goes by Emmy), the author of [“Dead or Alive?” Assessment of the Binary End-of-Event Outcome Indicator for the NEMSIS Public Research Dataset](https://doi.org/10.1080/10903127.2024.2389551), incredibly helpful and easy to work with (see the article for her contact details). When asked if the Python code emulating the STATA code used for her research paper was available for review, she mentioned that it wasn't available at that time but that it would be part of a code set that she would make publicly available early next year (2025).  Additionally, if you have a data use agreement with NEMSIS for the 2022 dataset (which you should once you request the data through the NEMSIS database help desk) and permission from the NEMSIS/TAC (she went ahead and asked them for permission for us), she would give you the computed indicators for 2022.  

The computed indicators she shared consisted of 304 csv files - each with 100,000 PCR's.  The PCRs are patient contact, ground transport by the 
method used in [Development of a Binary End-of-Event Outcome Indicator for the NEMSIS Public Release Research Dataset](https://doi.org/10.1080/10903127.2020.1794435)

Her description of the CSV Files is as follows:
"There are three fields:

PcrKey
Predicted —this is done using the MLB method.  1 is presumptively dead, 0 is presumptively alive, and -1 is a conflict where the method predicted both dead and alive.  (See my paper for the explanation.)  for your project, perhaps drop those with -1
Actual —these are definitive outcomes by the eoutcome.01 and .02 using the logic of MLB (also, see my paper).  1 is definitively dead, 0 is definitively alive, and -1 is unknown.  These give you the ground truth (if 1 or 0)."

If you have the PCR event #'s, this information will provide valuable information to verify the accuracy of your indicator.

## Recommended Next Steps

In addition to performing the troubleshooting steps for the script as previously mentioned, we recommend replicating the analyses with the outcome indicator that were completed in [Differences in Out-of-Hospital Cardiac Arrest Management and Outcomes across Urban  Suburban and Rural Settings](https://doi.org/10.1080/10903127.2021.2018076).  This included:

1. **Multivariable Logistic Regression**: Evaluating the "Presumptively Alive" Outcome
- Analysis: Logistic regression was used to estimate the likelihood of the patient being presumptively alive at the end of the EMS event. This outcome was derived as a composite indicator validated for use with the NEMSIS dataset.
- Purpose:
  - To evaluate disparities in OHCA outcomes across urban, suburban, and rural settings while controlling for key variables such as patient demographics, EMS response times, type of EMS care (basic life support [BLS] vs. advanced life support [ALS]), and treatment characteristics. The analysis aimed to identify how rural settings affected the probability of a positive outcome and to quantify the magnitude of these disparities compared to urban settings.

2. **Adjustment for Covariates:** Identifying Influential Factors
- Variables Controlled:
  - Demographics: Age and gender.
  - Response Characteristics: Response time, location type (private vs. public), and EMS level of care (ALS vs. BLS).
  - Clinical Factors: Bystander CPR, witnessed arrest, shockable initial rhythm, airway management techniques, and epinephrine administration.
- Purpose:
  - To identify which factors most strongly influenced the likelihood of being presumptively alive and to explore how these factors varied across urbanicity.
  - For example, the analysis examined whether delays in EMS response or lower rates of ALS care drove rural disparities.

3. **Sensitivity Analyses**
- Urbanicity Variable:
  - Included the originally-coded four categories: urban, suburban, rural, and wilderness.
  - Purpose: To ensure that merging wilderness cases into the rural category did not bias findings. Results confirmed that both rural and wilderness settings had lower adjusted odds of a favorable outcome.
- Handling Missing Data:
  - Multiple imputation was used to address missing data 
  - Purpose: To validate findings and ensure missing data did not bias results.

4. **Hosmer-Lemeshow Goodness-of-Fit Tests**
- Purpose:
  - To confirm that the logistic regression model adequately captured the relationship between covariates and the end-of-event indicator.

5. **Subgroup Analysis by Response Time**
- Analysis: Response times were analyzed as a continuous variable to assess their independent impact on the odds of being presumptively alive.
- Purpose:
  - To determine whether longer response times were key contributors to worse outcomes, particularly in rural areas.

6. **Interaction Effects**
- Analysis: Interaction terms were used to explore how urbanicity and other covariates (e.g., shockable rhythm, ALS vs. BLS care) jointly influenced the likelihood of being presumptively alive.
- Purpose:
  - To identify whether certain conditions (e.g., limited ALS availability in rural areas) exacerbated outcome disparities, providing insights into areas for targeted interventions.

Additionally, in the paper [“Dead or Alive?” Assessment of the Binary End-of-Event Outcome Indicator for the NEMSIS Public Research Dataset](https://doi.org/10.1080/10903127.2024.2389551), recommendations are made to:

1. **Report True Positive Rate (TPR) and True Negative Rate (TNR) Separately:**

- Justification: The TPR (accuracy of "dead" predictions) is significantly lower (61.8%) than the TNR (accuracy of "alive" predictions, 99.5%) across the dataset. Reporting these rates highlights class imbalance issues, especially the challenge of accurately identifying the minority class ("dead").
- Recommendation: When using the MLB method, TPR, and TNR should be explicitly stated to provide transparency about the reliability of the imputed binary outcome indicators.

2. **Interpret Accuracy Rates with Caution:**

- Observation: The overall accuracy rate is high (98.8%), but this can be misleading due to class imbalance, where the majority class ("alive") drives most of the accuracy.
- Recommendation: Balanced accuracy, which accounts for both classes equally, should be considered as a more informative metric in studies with skewed class distributions.

3. **Address Overfitting in the MLB Method:**
- Observation: The MLB method performs better on data from 2018 (its development year) compared to other years, indicating overfitting to specific criteria.
- Recommendation: Future projects/studies should refine the MLB method to reduce overfitting and ensure consistent performance across different dataset years.

4. **Future Direction:** Consider probabilistic approaches (e.g., Logit or Probit regression) rather than deterministic rules to improve prediction quality and capture uncertainty in the imputed outcomes.



