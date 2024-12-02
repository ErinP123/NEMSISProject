## Purpose of outcome_predictor.py

According to the article, [Development of a Binary End-of-Event Outcome Indicator for the NEMSIS Public Release Research Dataset](<docs/Development of a Binary End-of-Event Outcome Indicator for the NEMSIS Public Release Research Dataset.pdf>), emergency department and hospital discharge statuses are available for less than 2% of events recorded in the National EMS Information System (NEMSIS) Public Release Research dataset.

In order to address this gap in the dataset, the script, [outcome_predictor.py](data-analysis\src\outcome_predictor.py), mimics the binary end-of-event outcome indicator stata code that was used to estimate the secondary longer-term outcome of patients post event in the analysis completed per [Differences in Out-of-Hospital Cardiac Arrest Management and Outcomes across Urban  Suburban  and Rural Settings](<docs/Differences in Out-of-Hospital Cardiac Arrest Management and Outcomes across Urban  Suburban  and Rural Settings.pdf>), Supplemental Material, Appendix A, but used for the dataset of 2022 instead of 2018.  The script processes other available emergency medical data in the dataset to impute a binary outcome variable (`binary_outcome`), identifying whether a patient was presumptively "alive" (`1`) or "dead" (`0`) at the conclusion of an event. The associated criteria for classification that was used is listed below per the associated NEMSIS Elements and Codes of the Data Dictionary: 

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