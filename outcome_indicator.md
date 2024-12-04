
## Purpose of outcome_indicator.py

According to the article, [Development of a Binary End-of-Event Outcome Indicator for the NEMSIS Public Release Research Dataset](https://doi.org/10.1080/10903127.2020.1794435), emergency department and hospital discharge statuses are available for less than 2% of events recorded in the National EMS Information System (NEMSIS) Public Release Research dataset.

In order to address this gap in the dataset, we are developing a script that mimics the binary end-of-event outcome indicator that was used to estimate the secondary longer-term outcome of patients post event in the analysis completed per [Differences in Out-of-Hospital Cardiac Arrest Management and Outcomes across Urban  Suburban  and Rural Settings](https://doi.org/10.1080/10903127.2021.2018076), but used for the dataset of 2022 instead of 2018.  The script processes other available emergency medical data in the dataset to impute a binary outcome variable (`end_of_event`), identifying whether a patient was "presumptively alive" (`1`) or "presumptively dead" (`0`) at the conclusion of an event. The associated criteria for classification that was used is listed below per the associated NEMSIS Elements and Codes: 

---

### Criteria for Classification

#### **Presumptively Dead (0)**
- **MCI triage classification**: Deceased (`escene_08 == 2708009`).
- **Initial patient acuity**: Dead (`esituation_13 == 2813007`).
- **Disposition codes**: 
  - Dead at the scene (`edisposition_12` in `[4212013, 4212015, 4212019]`).
  - Destination: morgue (`edisposition_21 == 4221009`).
- **Final patient acuity**: Dead (`edisposition_19 == 4219007`).
- **Resuscitation not attempted due to futility or DNR** (`earrest_03` in `[3003007, 3003009]`).
- **Failed resuscitation efforts**:
  - No return of spontaneous circulation (ROSC) (`earrest_12 == 3012001`).
  - Resuscitation discontinued (DNR/obvious death) (`earrest_16` in `[3016001, 3016005]`).
  - Expired in the field (`earrest_18 == 3018003`).
- **Non-perfusing rhythm at ED arrival** (`earrest_17` in `[9901001, 9901003, 9901035, 9901065, 9901067, 9901071]`).

#### **Presumptively Alive (1)**
- **Cardiac arrest not documented as dead**: `earrest_01 == 3001001`.
- **Resuscitation discontinued due to ROSC** (`earrest_16 == 3016011`).
- **Perfusing rhythm with pulse at ED arrival** (`earrest_17 == 9901069`).
- **ROSC achieved in the field** (`earrest_18 == 3018007`).
- **Disposition codes**:
  - Treated/released or transported with positive outcomes (`edisposition_12` in `[4212021, 4212025, 4212027, 4212033, 4212035, 4212037]`).
  - Final acuity: non-critical (`edisposition_19` in `[4219003, 4219005]`).
- **Viable vital signs**: Systolic blood pressure between 60 and 280 (`evitals_06`).

---

The study,[“Dead or Alive?” Assessment of the Binary End-of-Event Outcome Indicator for the NEMSIS Public Research Dataset](https://doi.org/10.1080/10903127.2024.2389551), analyzed the validity of this imputation method. The analysis suggests that the imputation is "reasonably" good. They further recommend 
>We recommend reporting of True Positive Rate (“dead” prediction accuracy) and True Negative Rate (“alive” prediction accuracy) when applying the imputation method for analyses of NEMSIS data.
We will include these accuracy rates.
