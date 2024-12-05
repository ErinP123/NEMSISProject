## Summary of article

### Citation
Peters, G. A., Ordoobadi, A. J., Panchal, A. R., & Cash, R. E. (2022). Differences in Out-of-Hospital Cardiac Arrest Management and Outcomes across Urban, Suburban, and Rural Settings. Prehospital Emergency Care, 27(2), 162–169. https://doi.org/10.1080/10903127.2021.2018076

### Access
https://www.tandfonline.com/doi/pdf/10.1080/10903127.2021.2018076
### Abbreviations
OHCA - Out of Hospital Cardiac Arrest  
NEMSIS - National Emergency Medical Services Informational System  
CPR - cardiopulmonary resuscitation  
ROSC - return of spontaneous circulation  
ALS - Advanced Life Support  
BLS - Basic Life Support
### Note: 
Sections pulled from abstract with additional notes from the reader
### Background
>Rural prehospital care settings are underrepresented in the out-of-hospital cardiac arrest (OHCA) literature. This study aimed to describe treatment patterns and the odds of a favorable patient outcome (e.g., return of spontaneous circulation (ROSC) or being presumptively alive at the end of the incident) among rural OHCA patients in the U.S.
#### Notes:
- Based on 2018 data, rate of ROSC estimated to be 27.9% and rate of survival to hospital discharge approx 10%, EMS care critical to these outcomes(see paper for citations)  
- Norway study showed lower rates of survival to hospital for patients in rural settings, other studies with small datasets have also shown this  
- Study aims to test this hypothesis  
- Further, this study looks for differences in setting and treatment that might explain the differences in outcomes 

### Methods
>Using the 2018 National Emergency Medical Services Informational System (NEMSIS) dataset, we analyzed OHCA incidents where an emergency medical services (EMS) unit provided cardiopulmonary resuscitation (CPR) and either terminated the resuscitation or completed transport. We excluded traumatic injuries, pediatric patients, and incidents with response time >60 minutes. The primary outcome was ROSC at any time during the EMS incident. The secondary outcome was a binary end-of-event indicator previously described for use in NEMSIS to estimate longer-term outcomes. Multivariable logistic regression was performed for each outcome measure comparing rural, suburban, and urban settings while controlling for key factors.

#### Notes
- 9,599 EMS agencies from 43 states out of approx 23,000 total agencies in the US
- Each record is one EMS unit dispatched
- Cases used in this study 
    - include incidents where EMS used CPR
    - exclude incidents with child patients or if traumatic injury
    - exclude if EMS response time > 60 minutes
    - only include when just one EMS unit provided treatment to avoid double counting
- On Urban/Rural Classification
    - 2013 codes from USDA from the NEMSIS dataset
    - small number of wilderness incidents so lumped with rural
- Primary outcome was whether ROSC was documented at any point
- Secondary outcome whether patient was alive at end of EMS event (see citation Miller et al, see Appendix 2 for this paper) based on combination of variables (eOutcome.01 eOutcome.02)
- included patient demographics, response time, EMS level of care, location (public/private), and resuscitation specific variables (see citations)
- compared rural (rural plus wilderness) to urban/suburban using X^2 tests (categorical) and two sided student's t-tests for continuous variables
- Multivariable logistic regressed for the primary and secondary outcomes for EMS treated OHCA in rural, suburban, and urban settings, controlling for covariates
- assess model fit with Hosmer-Lemeshow goodness-of-fit test using random subsets of overall dataset (see citations)
- After fitting, ran Hosmer-Lemeshow test with 100 random samples with replacement n = 1000
- tested with urban, suburban, rural, and wilderness all separate to make sure lumping wilderness didn't skew
- I don't understand this but they also repeated the modeling after using data imputation to handle missing data 
    - Data imputation means replacing missing values with random? or other values? I still don't get it https://www.simplilearn.com

### Results
>A total of 64,489 OHCA incidents were included, with 5,601 (8.9%) in rural settings. Among the full sample of OHCA incidents, ROSC was achieved in 20,578 (33.6%) cases, including 29.2% in rural settings and 34.1% in urban or suburban settings (p<0.001). Advanced life support units responded to 95.3% of all calls, and a greater proportion of rural OHCA incidents were managed by basic life support units (7.4% vs. 4.2%, p<0.001). Rural OHCA incidents had longer response times (7.5 vs. 5.9 minutes, p<0.001), and rural patients were less likely to receive epinephrine (69.3% vs. 73.3%, p<0.001). Further, EMS clinicians in rural areas were more likely to use mechanical CPR (29.5% vs. 27.6%, p<0.01) and were less likely to perform advanced airway management (48.5% vs. 54.2%, p<0.001). Rural patients had lower odds of achieving ROSC than urban patients after controlling for other factors (OR 0.81, 95% CI: 0.75–0.87). Rural patients also had lower odds of having a positive end-of-event outcome (i.e., presumptively alive) after controlling for other factors (OR 0.86, 95% CI: 0.79–0.93).

#### Notes
- I am still confused about what "other factors" they are controlling for. Need to re-read and look at appendix to figure this out. Maybe patient demographics and setting?
- No significant differences in rates of CPR before EMS arrival, OHCA witnessed by EMS, or shockable initial rhythm
- Analysis performed on 47,666 complete records
- Rural OHCA patients had 19% lower chance of ROSC than urban after controlling for other factors(what are those other factors, check table 2)
### Conclusions
>In this national sample of EMS-treated OHCAs, rural patients had lower odds of a favorable outcome (e.g., ROSC or presumptively alive) compared to those in urban settings.
#### Notes

### Notes on Limitations
- Not all EMS agencies report, and in fact less than half so data not random or complete
- Can not infer causation
- Measure for survival is based on composite variable, can't be sure
