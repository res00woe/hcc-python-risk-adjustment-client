# hcc-python-risk-adjustment-client

## Problem Statement
- Risk adjustment score calculations change every year because health status, medical coding, spending benchmarks, 
and model calibration parameters shift annually to keep payments aligned with actual care costs.
- Risk adjustment score (such as CMS-HCC Risk Adjustment Factor [RAF] or HHS-HCC) calculation is 
transitioning from SAS to Python because Python is open-source, widely taught, and integrates easily with 
modern data pipelines, while CMS is phasing out SAS releases in favor of Python.
- Risk adjustment score calculations are hard to keep up with because regulators update the underlying clinical mappings, 
phase in competing model versions over multiple years, and shift technical software frameworks simultaneously.
- In healthcare analytics (particularly under Centers for Medicare & Medicaid Services CMS-HCC and HHS-HCC programs), 
keeping scoring pipelines accurate requires tracking moving targets across clinical, regulatory, and engineering layers.

## Project Title
- Developed Batch and Real-time Risk Factor Score Calculations API based on the CMS released Python codes.
  - Batch Risk Adjustment Calculations allow healthcare organizations, value-based care groups, 
    and payers to programmatically process a bulk volumes of patient data — such as demographics 
    and ICD-10 diagnosis codes — to calculate Risk Adjustment Factor (RAF) scores for large member populations. 
  - In healthcare value-based care - such as Medicare Advantage (CMS-HCC) and ACA Marketplace plans - 
    batch processing handles thousands of patient encounters, claims, and medical charts at once rather than one by one.
  - Swagger API Documents: https://batch-riskadj-ffecc7g0afevccce.westus3-01.azurewebsites.net/docs
- Proof of Concept UI - it is a minimal, bare-bones user interface built to test whether a proposed feature, interaction, or technical workflow is feasible before investing in full design or development: https://batch-riskadj-ffecc7g0afevccce.westus3-01.azurewebsites.net

## Usage
CMS_HCC Release: Payment Year 2026 Midyear/Final, Payment Year 2027 Initial
HHS_HCC Release: Benefit Year 2025 Final, Benefit Year 2026 Proposed
RxHCC Release: Payment Year 2026 Midyear/Final, Payment Year 2027 Initial

## References
- Interactive Risk Adjustment Calculator (ASP.NET):
-- https://www.medicareinformatics.com/ValueBasedReimburse/RenewRiskScoreCalculator
- Proof of Concept UI: it is a minimal, bare-bones user interface built to test whether a proposed feature, interaction, or technical workflow is feasible before investing in full design or development:
-- https://batch-riskadj-ffecc7g0afevccce.westus3-01.azurewebsites.net

## Test Clients
- **delete_complete_task.py** - delete a task from the complete queue
- **download_task.py** - download sample input parameter CSV files and sample output CSV and JSON files for CMS-HCC and HHS-HCC
- **purge_queue.py** - purge tasks in enqueued (pending), scheduled, and completed queues.
- **query_queue.py** - query tasks in enqueued (pending), scheduled, and completed queues.
- **revoke_task.py** - revoke a task in enqueued (pending) status.
- **signup_signin.py** - register a new user and signin (get authentication token)
- **submit_enqueue_task.py** - submit a batch CMS-HCC jobs and query its status.
- **submit_job_cmshcc.py** - submit a real-time CMS-HCC jobs and query its status.
- **submit_job_hhshcc.py** - submit a real-time HHS-HCC jobs and query its status.
- **submit_job_rxhcc.py** - submit a real-time RxHCC jobs and query its status.
- **submit_job_esrd.py** - submit a real-time ESRD jobs and query its status.
- **submit_schedule_task.py** - submit a scheduled CMS-HCC task and query its status.
- **submit_task_cmshcc.py** - submit a CMS-HCC batch task and query its status.
- **submit_task_hhshcc.py** - submit a HHS-HCC batch task and query its status.
- **transform_client_cmshcc.py** - submit multiple CMS-HCC batch tasks and query their status.
- **transform_client_hhshcc.py** - submit multiple HHS-HCC batch tasks and query their status.

# CMS-HCC Risk Score Calculation

## Purpose 
This program creates CMS-HCC risk factor scores for a set of beneficiaries with their demographics and ICD-10 diagnoses. 

## Output
Scoring output contains all continued enrollee and new enrollee flags and variables for each person regardless of enrollment status, leaving the user to decide which variables are relevant for each person. 

## Payment Year and Model Selection
- **Payment Year** – the specific calendar year in which CMS issues risk-adjusted capitated payments to Medicare Advantage (MA) plans
- **Model** – CMS_HCC
- **Version** – (v22 or v28) - v22 (PACE), v28 (Non-PACE)
- **Release** – (Initial, Midyear, Final) - two releases from CMS Initial and Midyear/Final. Midyear and Final are identical.

## Input Parameter CSV File - Enrollee Level
– includes demographic and enrollment information with the following variables
- **ID** – unique identifier, string or numeric (will programmatically be converted to a string for consistency)
- **DOB** – string value in format specified in the run_spec in the config.py file
- **SEX** – integer value coded 1 for male and 2 for female
- **MODEL_SEGMENT** - eligibility segment of the patient.
   - "CFA": Community Full Benefit Dual Aged (Age >= 65)
   - "CFD": Community Full Benefit Dual Disabled (Age < 65)
   - "CNA": Community NonDual Aged (Age >= 65)
   - "CND": Community NonDual Disabled (Age < 65)
   - "CPA": Community Partial Benefit Dual Aged (Age >= 65)
   - "CPD": Community Partial Benefit Dual Disabled (Age < 65)
   - "INS": Long Term Institutional Continuing Enrollee (live in an institution > 90 days)
   - "NE": New Enrollee
   - "SNP": New Enrollee in Chronic Condition Special Needs Plans (C-SNPs)
- **OREC** – integer value coded as 0 (old age or OASI), 1 (disability or DIB), 2 (ESRD), or 3 (both DIB and ESRD)
- **MCAID** – indicator variable for Medicaid enrollment (in the payment year) for New Enrollees 

-- **LTIMCAID** – indicator variable for Medicaid enrollment (in the payment year). Not included as parameter since this value can be retrieved in indicator variable for Medicaid enrollment (in the payment year)
-- **NEMCAID** – indicator variable for Medicaid enrollment (in the payment year) for New Enrollees. Just renamed to MCAID.

## Scoring of a Beneficiary with Diagnosis Codes
To execute a scoring run, at minimum beneficiary attributes are needed: gender, orec, medicaid, age and/or DOB, 
and population. A list of diagnosis codes (ICD-10) can be provided as appropriate.

Population values are contingent upon the model chosen, for Community models it is generally:

CNA - Community, Non Dual, Aged (default)
CND - Community, Non Dual, Disabled
CPA - Community, Partial Dual, Aged
CPD - Community, Partial Dual, Disabled
CFA - Community, Full Dual, Aged
CFD - Community, Full Dual, Disabled
INS - Institutional
NE - CMS New Enrollee

## Sample CMS-HCC Input Parameter CSV - Enrollee Level
https://batch-riskadj-ffecc7g0afevccce.westus3-01.azurewebsites.net/download-sample-cmshcc-input-csv
```csv
ID,SEX,DOB,MODEL_SEGMENT,OREC,MCAID,ICD10
MBR001,F,10/14/1958,CNA,0,0,"E0821,E0865,F323"
MBR001A,F,10/14/1968,CFD,1,1,
MBR002,M,6/30/1956,CNA,0,0,"C50312,E1152,F0150,I70409"
MBR003,M,4/8/1959,CPA,1,1,"A3681,E1152,F332,I5020,J9509,T343"
MBR003INSA,M,4/8/1956,INS,0,0,"A3681,E1152,F332,I5020,J9509,T343"
MBR003INSB,M,4/8/1956,INS,0,1,"A3681,E1152,F332,I5020,J9509,T343"
MBR003INSC,M,4/8/1956,INS,1,0,"A3681,E1152,F332,I5020,J9509,T343"
MBR003INSD,M,4/8/1956,INS,1,1,"A3681,E1152,F332,I5020,J9509,T343"
MBR004,M,4/8/1960,NE,0,0,
MBR004A,M,4/8/1960,NE,1,0,
MBR004B,M,4/8/1960,NE,0,1,
MBR005,M,4/8/1960,NE,1,1,
MBR006,M,4/8/1960,SNP,0,0,
MBR007,M,4/8/1960,SNP,1,0,
MBR008,M,4/8/1960,SNP,0,1,
MBR009,M,4/8/1960,SNP,1,1,
```

### Sample CMS-HCC Output CSV
https://batch-riskadj-ffecc7g0afevccce.westus3-01.azurewebsites.net/download-sample-cmshcc-output-csv
```csv
ID,F55_59,F65_69,M65_69,M70_74,MCAID_NORIGDIS_NEM66,MCAID_ORIGDIS_NEM66,NMCAID_NORIGDIS_NEM66,NMCAID_ORIGDIS_NEM66,OriginallyDisabled_Male,ORIGDIS,LTIMCAID,HCC23,HCC37,HCC127,HCC152,HCC155,HCC211,HCC226,HCC263,D2,D4,D5,DIABETES_HF_V28,DEMOGRAPHIC_FACTOR,CAPTURED_HCCS,CAPTURED_HCCS_AFTER_HIER,DISEASE_RELATIVE_FACTOR,HCC_COUNTS,HCC_COUNT_FACTOR,RAW_RISK_SCORE,NORMALIZATION_FACTOR,NORMALIZED_RISK_SCORE,PAYMENT_RISK_SCORE
MBR001,,0.33,,,,,,,,,,,0.166,,0.484,,,,,0.0,,,,0.33,"37, 38, 152","37, 152",0.65,2.0,0.0,0.98,1.079,0.908,0.854
MBR001A,0.421,,,,,,,,,,,,,,,,,,,,,,,0.421,,,0.0,,,0.421,1.079,0.39,0.367
MBR002,,,,0.396,,,,,,,,0.186,0.166,0.341,,,,,1.118,,0.0,,,0.396,"23, 37, 127, 263","23, 37, 127, 263",1.811,4.0,0.0,2.207,1.079,2.045,1.924
MBR003,,,0.375,,,,,,0.075,,,,0.166,,,0.269,1.022,0.311,1.007,,,0.016,0.164,0.45,"37, 155, 211, 226, 227, 263","37, 155, 211, 226, 263",2.939,5.0,0.016,3.405,1.079,3.156,2.97
MBR003INSA,,,,1.224,,,,,,,,,0.28,,,0.199,1.57,0.217,0.696,,,0.0,0.209,1.224,"37, 155, 211, 226, 227, 263","37, 155, 211, 226, 263",3.171,5.0,0.0,4.395,1.079,4.073,3.833
MBR003INSB,,,,1.224,,,,,,,0.13,,0.28,,,0.199,1.57,0.217,0.696,,,0.0,0.209,1.354,"37, 155, 211, 226, 227, 263","37, 155, 211, 226, 263",3.171,5.0,0.0,4.525,1.079,4.194,3.947
MBR003INSC,,,,1.224,,,,,,0.0,,,0.28,,,0.199,1.57,0.217,0.696,,,0.0,0.209,1.224,"37, 155, 211, 226, 227, 263","37, 155, 211, 226, 263",3.171,5.0,0.0,4.395,1.079,4.073,3.833
MBR003INSD,,,,1.224,,,,,,0.0,0.13,,0.28,,,0.199,1.57,0.217,0.696,,,0.0,0.209,1.354,"37, 155, 211, 226, 227, 263","37, 155, 211, 226, 263",3.171,5.0,0.0,4.525,1.079,4.194,3.947
MBR004,,,,,,,0.576,,,,,,,,,,,,,,,,,0.576,,,,,,0.576,1.079,0.534,0.502
MBR004A,,,,,,,,1.155,,,,,,,,,,,,,,,,1.155,,,,,,1.155,1.079,1.07,1.007
MBR004B,,,,,1.234,,,,,,,,,,,,,,,,,,,1.234,,,,,,1.234,1.079,1.144,1.077
MBR005,,,,,,1.959,,,,,,,,,,,,,,,,,,1.959,,,,,,1.959,1.079,1.816,1.709
MBR006,,,,,,,0.944,,,,,,,,,,,,,,,,,0.944,,,,,,0.944,1.079,0.875,0.823
MBR007,,,,,,,,1.659,,,,,,,,,,,,,,,,1.659,,,,,,1.659,1.079,1.538,1.447
MBR008,,,,,1.422,,,,,,,,,,,,,,,,,,,1.422,,,,,,1.422,1.079,1.318,1.24
MBR009,,,,,,2.15,,,,,,,,,,,,,,,,,,2.15,,,,,,2.15,1.079,1.993,1.875
```

### Sample CMS-HCC Output JSON
https://batch-riskadj-ffecc7g0afevccce.westus3-01.azurewebsites.net/download-sample-cmshcc-output-json
```json
{
    "MBR001": {
        "demographics": [
            {
                "variable": "F65_69",
                "description": "Female 65-69",
                "title": "Demographic Base (Age & Gender) Factor",
                "value": 0.33
            }
        ],
        "diseases": [
            {
                "variable": "HCC37",
                "description": "Diabetes with Chronic Complications",
                "title": "HCC Score",
                "value": 0.166
            },
            {
                "variable": "HCC152",
                "description": "Psychosis, Except Schizophrenia",
                "title": "HCC Score",
                "value": 0.484
            }
        ],
        "hcc_counts": [
            {
                "variable": "D2",
                "description": "2 payment HCCs",
                "title": "Payment HCC Counts Factor",
                "value": 0.0
            }
        ],
        "summaries": [
            {
                "variable": "DEMOGRAPHIC_FACTOR",
                "title": "Demographic Factor",
                "value": 0.33
            },
            {
                "variable": "CAPTURED_HCCS",
                "title": "Captured CCs",
                "value": "37, 38, 152"
            },
            {
                "variable": "CAPTURED_HCCS_AFTER_HIER",
                "title": "Captured HCCs (after applying HCC Hierarchies)",
                "value": "37, 152"
            },
            {
                "variable": "DISEASE_RELATIVE_FACTOR",
                "title": "Disease Relative Factor",
                "value": 0.65
            },
            {
                "variable": "HCC_COUNTS",
                "title": "HCC Counts",
                "value": 2
            },
            {
                "variable": "HCC_COUNT_FACTOR",
                "title": "HCC Count Factor",
                "value": 0.0
            },
            {
                "variable": "RAW_RISK_SCORE",
                "title": "Raw Risk Score",
                "value": 0.98
            },
            {
                "variable": "NORMALIZATION_FACTOR",
                "title": "Normalization Factor for Payment Year 2027",
                "value": 1.079
            },
            {
                "variable": "NORMALIZED_RISK_SCORE",
                "title": "Normalized Risk Score",
                "value": 0.908
            },
            {
                "variable": "PAYMENT_RISK_SCORE",
                "title": "Payment Risk Score",
                "value": 0.854
            }
        ]
    },
    "MBR006": {
        "demographics": [
            {
                "variable": "NMCAID_NORIGDIS_NEM66",
                "description": "Baseline \u2013 Neither Medicaid nor Originally Disabled Male 66",
                "title": "Demographic Base (Age & Gender) Factor",
                "value": 0.944
            }
        ],
        "summaries": [
            {
                "variable": "DEMOGRAPHIC_FACTOR",
                "title": "Demographic Factor",
                "value": 0.944
            },
            {
                "variable": "RAW_RISK_SCORE",
                "title": "Raw Risk Score",
                "value": 0.944
            },
            {
                "variable": "NORMALIZATION_FACTOR",
                "title": "Normalization Factor for Payment Year 2027",
                "value": 1.079
            },
            {
                "variable": "NORMALIZED_RISK_SCORE",
                "title": "Normalized Risk Score",
                "value": 0.875
            },
            {
                "variable": "PAYMENT_RISK_SCORE",
                "title": "Payment Risk Score",
                "value": 0.823
            }
        ]
    },
    "MBR009": {
        "demographics": [
            {
                "variable": "MCAID_ORIGDIS_NEM66",
                "description": "Medicaid and Originally Disabled Male 66",
                "title": "Demographic Base (Age & Gender) Factor",
                "value": 2.15
            }
        ],
        "summaries": [
            {
                "variable": "DEMOGRAPHIC_FACTOR",
                "title": "Demographic Factor",
                "value": 2.15
            },
            {
                "variable": "RAW_RISK_SCORE",
                "title": "Raw Risk Score",
                "value": 2.15
            },
            {
                "variable": "NORMALIZATION_FACTOR",
                "title": "Normalization Factor for Payment Year 2027",
                "value": 1.079
            },
            {
                "variable": "NORMALIZED_RISK_SCORE",
                "title": "Normalized Risk Score",
                "value": 1.993
            },
            {
                "variable": "PAYMENT_RISK_SCORE",
                "title": "Payment Risk Score",
                "value": 1.875
            }
        ]
    }
}
```

# HHS-HCC Risk Score Calculation

## Purpose

This program creates risk factor scores for a set of beneficiaries with their demographics, ICD-10 diagnoses, National Drug Codes (NDCs), and Healthcare Common Procedure Coding System (HCPCS) codes. 

## Output
Scoring output contains all continued enrollee and new enrollee flags and variables for each person regardless of enrollment status, leaving the user to decide which variables are relevant for each person.

# User Run Steps

## 1.
Follow steps 1 and 2 in the `user_runbook.md` to ensure that all requirements are installed and configurable.

## 2.
Edit user-defined parameters in the `run_spec` variable within the `config.py` file, located in the local folder. The file has variables initialized such that the user is only expected to change the value of the following variables within the `run_spec` dictionary.

- **switch_edits** – a Boolean value indicating the use of MCE (Medicare Code Editor) age criteria when performing the ICD-10 mappings, see `run_spec` (a dictionary with keys indicating switch values) to indicate True or False  
- **date_format** – indicates the date format in the user-defined beneficiaries file, such that the string is a type of format recognized by the Python datetime library  
  - Example: `"%m/%d/%Y"` → `1/21/1950`  
  - Example: `"YYYYMMDD"` → `19500121`  
- **intermediate_variable_output_switches** – a dict indicating the desired intermediate variables to include in the final output; turning these switches on allows users to review the intermediate steps the software takes in preparing model inputs and outputs  
  - True = on  
  - False = off  



## Benefit Year and Model Selection
- **Benefit Year** - the calendar year (January 1 through December 31) of health insurance coverage during which diagnoses are captured and used to calculate risk scores and risk adjustment transfers for that same year.
- **Model** - 'HHS_HCC'
## Input Parameter CSV File - Enrollee Level
Includes unique person-level demographic and enrollment information with the following variables:
- **ID** – unique identifier, string or numeric (will programmatically be converted to a string for consistency)  
- **SEX** – integer value coded M for male and F for female
- **DOB** – string value date format in mm/dd/yyyy
- **METAL** – string value for enrollee’s plan level: PLATINUM, GOLD, SILVER, BRONZE, CATASTROPHIC,
- **CSR_INDICATOR** – integer value 1–11, not missing; person-level indicator; enrollees who qualify for cost-sharing reductions or those enrolled in premium assistance Medicaid alternative plans will be assigned CSR_INDICATOR = 1–11; non-CSR recipients will be assigned CSR_INDICATOR = 1  
- **ENROLDURATION** – integer value 1–12 based on months enrolled in plan in benefit year as defined by days  
- **ICD10_LIST** - list of ICD-10 diagnosis codes delimited by either comma or space characters. You can include the service date directly after each diagnosis code using colon (:) as a delimiter (e.g., E11.9:11/25/2026,F322:10/23/2026,...). If the service date is not included, then the last day of benefit year is used for convention.
- **HCPCS_LIST** list of Healthcare Common Procedure Coding System (HCPCS) codes delimited by either comma or space characters.
- **NDC_LIST** list of National Drug Code (NDC) codes delimited by either comma or space characters.

-- **AGE_LAST** – integer value representing age as of last day of enrollment in benefit year. This value is calculated in program and you do not need to include in the parameter file.   

### Sample HHS-HCC Input CSV Enrollee Level Parameter File
https://batch-riskadj-ffecc7g0afevccce.westus3-01.azurewebsites.net/download-sample-hhshcc-input-csv
```csv
ID,SEX,DOB,METAL,CSR_INDICATOR,ENROLDURATION,ICD10_LIST,HCPCS_LIST,NDC_LIST
ADLT001,M,10/14/1986,PLATINUM,1,8,"A021:5/23/2026,A072:5/23/2026,I8501:10/23/2026,K56690:2/3/2026,D67:2/3/2026,F19939:12/23/2026","","67546011112,0014399270"
ADLT002,M,10/14/1980,SILVER,3,3,"B20,E089,F1120","J1815","65862005524,49702022613,00006307402,00049017001,00169406012"
ADLT003,M,10/14/2002,BRONZE,1,12,"F322,J4521","","68788678301,00173071522"
CHLD001,M,5/5/2021,SILVER,3,12,"E840,J410,Q984","",""
CHLD002,F,5/5/2012,PLATINUM,1,12,"K282,C9150,D4621,F3481","",""
CHLD003,M,5/5/2010,BRONZE,1,12,"E440,D571,J1520,I83205,Q791","",""
INFT001,F,10/14/2025,PLATINUM,1,8,"C9100:5/23/2026,P910:5/23/2026,Q909:10/23/2026,C91Z0:2/3/2026","",""
INFT002,M,5/5/2026,SILVER,3,3,"P0736,P0414,P2981","",""
INFT003,F,5/5/2026,GOLD,1,12,"P0821,P5929","",""
```

### Sample HHS-HCC CSV Output
https://batch-riskadj-ffecc7g0afevccce.westus3-01.azurewebsites.net/download-sample-hhshcc-output-csv
```csv
ID,AGE0_MALE,MAGE_LAST_5_9,FAGE_LAST_10_14,MAGE_LAST_15_20,MAGE_LAST_21_24,MAGE_LAST_40_44,MAGE_LAST_45_49,AGE0_MALE,HHS_HCC001,HHS_HCC002,HHS_HCC006,HHS_HCC023,HHS_HCC035_2,HHS_HCC042,HHS_HCC045,HHS_HCC066,HHS_HCC070,HHS_HCC088,HHS_HCC097,HHS_HCC159,HHS_HCC163,HHS_HCC217,G01,G06A,G09A,G15A,SEVERE,IHCC_SEVERITY4,IHCC_TERM,IHCC_PREMATURE_MULTIPLES,AGE1_X_SEVERITY4,PREMATURE_MULTIPLES_X_SEVERITY4,SEVERE_HCC_COUNT3,SEVERE_HCC_COUNT4,SEVERE_HCC_COUNT6,TERM_X_SEVERITY4,HCC_ED3,RXC_01,RXC_02,RXC_06,RXC_01_X_HCC001,RXC_06_X_HCC018_019_020_021,CAPTURED_CCS,CAPTURED_HCCS_AFTER_HIER,CAPTURED_HCCS_AFTER_GROUP,CAPTURED_RXCS,RAW_SCORE,CSR_VARIANT_FACTOR,CSR_ADJUSTED_SCORE
ADLT001,,,,,,0.277,,,,8.766,8.503,,2.216,,4.905,73.946,,,,,,,,,1.499,,True,,,,,,,,-3.156,,,,,,,,"002, 006, 035_2, 045, 066, 082","002, 006, 035_2, 045, 066, 082","002, 006, 035_2, 045, 066",,96.956,1.0,96.956
ADLT002,,,,,,,0.171,,0.054,,,,,,,,,,,,,,0.142,,1.281,,,,,,,,,,,,2.543,4.309,7.736,1.022,2.81,0.499,"001, 021, 082","001, 021, 082",001,"01, 02, 06",20.567,1.12,23.035
ADLT003,,,,,0.062,,,,,,,,,,,,,0.632,,,,,,,,0.379,,,,,,,,,,,,,,,,,"088, 161_2","088, 161_2",088,,1.073,1.0,1.073
CHLD001,,0.1,,,,,,,,,,,,,,,,,0.692,50.808,,,,,,,,,,,,,,,,,,,,,,,"097, 159, 161_1","097, 159","097, 159",,51.6,1.12,57.792
CHLD002,,,0.221,,,,,,,,,,,18.317,,,,2.588,,,,,,12.776,,,True,,,,,,-10.55,,,,,,,,,,"042, 067, 088","042, 067, 088","042, 088",,23.352,1.0,23.352
CHLD003,,,,0.101,,,,,,,,18.905,,,,,2.993,,,,11.852,2.04,,,,,True,,,,,,,-8.937,,,,,,,,,"023, 070, 163, 217","023, 070, 163, 217","023, 070, 163, 217",,26.954,1.0,26.954
INFT001,,,,,,,,,,,,,,,,,,,,,,,,,,,,True,,,12.321,,,,,,,,,,,,"009, 010, 097, 122","009, 097, 122","009, 097, 122",,12.321,1.0,12.321
INFT002,0.541,,,,,,,0.541,,,,,,,,,,,,,,,,,,,,True,,True,,27.114,,,,,,,,,,,"082, 127, 247","082, 127, 247","082, 127, 247",,27.655,1.12,30.974
INFT003,,,,,,,,,,,,,,,,,,,,,,,,,,,,True,True,,,,,,,15.543,,,,,,,"035_1, 249","035_1, 249","035_1, 249",,15.543,1.0,15.543
```

### Sample HHS-HCC JSON Output
https://batch-riskadj-ffecc7g0afevccce.westus3-01.azurewebsites.net/download-sample-hhshcc-output-json
```json
{
    "ADLT001": {
        "demographics": [
            {
                "variable": "MAGE_LAST_40_44",
                "title": "Age 40-44, Male",
                "value": 0.277
            }
        ],
        "diseases": [
            {
                "variable": "HHS_HCC002",
                "title": "Septicemia, Sepsis, Systemic Inflammatory Response Syndrome/Shock",
                "value": 8.766
            },
            {
                "variable": "HHS_HCC035_2",
                "title": "Chronic Liver Failure/End-Stage Liver Disorders",
                "value": 2.216
            },
            {
                "variable": "HHS_HCC045",
                "title": "Intestinal Obstruction",
                "value": 4.905
            },
            {
                "variable": "HHS_HCC006",
                "title": "Opportunistic Infections",
                "value": 8.503
            },
            {
                "variable": "HHS_HCC066",
                "title": "Hemophilia",
                "value": 73.946
            },
            {
                "variable": "G09A",
                "title": "Substance Use Disorders (Severe)",
                "value": 1.499
            },
            {
                "variable": "SEVERE",
                "title": "Severe illness indicator",
                "value": true
            },
            {
                "variable": "SEVERE_HCC_COUNT6",
                "title": "Severe illness, 6 HCCs",
                "value": -3.156
            }
        ],
        "rxcs": [],
        "rxc_hccs": [],
        "summaries": [
            {
                "variable": "CAPTURED_CCS",
                "title": "Captured CCs",
                "value": "002, 006, 035_2, 045, 066, 082"
            },
            {
                "variable": "CAPTURED_HCCS_AFTER_HIER",
                "title": "Captured HCCs (after applying HCC Hierarchies)",
                "value": "002, 006, 035_2, 045, 066, 082"
            },
            {
                "variable": "CAPTURED_HCCS_AFTER_GROUP",
                "title": "Captured HCCs (after applying Grouped HCCs)",
                "value": "002, 006, 035_2, 045, 066"
            },
            {
                "variable": "CAPTURED_RXCS",
                "title": "Captured RXCs",
                "value": ""
            },
            {
                "variable": "RAW_SCORE",
                "title": "Raw Score - SCORE_ADULT_PLATINUM",
                "value": 96.956
            },
            {
                "variable": "CSR_VARIANT_FACTOR",
                "title": "CSR Variant Factor",
                "value": 1.0
            },
            {
                "variable": "CSR_ADJUSTED_SCORE",
                "title": "CSR Adjusted Score - CSR_ADJUSTED_SCORE_ADULT_PLATINUM",
                "value": 96.956
            }
        ]
    },
    "CHLD001": {
        "demographics": [
            {
                "variable": "MAGE_LAST_5_9",
                "title": "Age 5-9, Male",
                "value": 0.1
            }
        ],
        "diseases": [
            {
                "variable": "HHS_HCC159",
                "title": "Cystic Fibrosis",
                "value": 50.808
            },
            {
                "variable": "HHS_HCC097",
                "title": "Down Syndrome, Fragile X, Other Chromosomal Anomalies, and Congenital Malformation Syndromes",
                "value": 0.692
            }
        ],
        "rxcs": [],
        "rxc_hccs": [],
        "summaries": [
            {
                "variable": "CAPTURED_CCS",
                "title": "Captured CCs",
                "value": "097, 159, 161_1"
            },
            {
                "variable": "CAPTURED_HCCS_AFTER_HIER",
                "title": "Captured HCCs (after applying HCC Hierarchies)",
                "value": "097, 159"
            },
            {
                "variable": "CAPTURED_HCCS_AFTER_GROUP",
                "title": "Captured HCCs (after applying Grouped HCCs)",
                "value": "097, 159"
            },
            {
                "variable": "CAPTURED_RXCS",
                "title": "Captured RXCs",
                "value": ""
            },
            {
                "variable": "RAW_SCORE",
                "title": "Raw Score - SCORE_CHILD_SILVER",
                "value": 51.6
            },
            {
                "variable": "CSR_VARIANT_FACTOR",
                "title": "CSR Variant Factor",
                "value": 1.12
            },
            {
                "variable": "CSR_ADJUSTED_SCORE",
                "title": "CSR Adjusted Score - CSR_ADJUSTED_SCORE_CHILD_SILVER",
                "value": 57.792
            }
        ]
    },
    "INFT001": {
        "demographics": [],
        "diseases": [
            {
                "variable": "IHCC_SEVERITY4",
                "title": "Infant HCC Severity",
                "value": true
            },
            {
                "variable": "AGE1_X_SEVERITY4",
                "title": "Age1 * Severity Level 4",
                "value": 12.321
            }
        ],
        "rxcs": [],
        "rxc_hccs": [],
        "summaries": [
            {
                "variable": "CAPTURED_CCS",
                "title": "Captured CCs",
                "value": "009, 010, 097, 122"
            },
            {
                "variable": "CAPTURED_HCCS_AFTER_HIER",
                "title": "Captured HCCs (after applying HCC Hierarchies)",
                "value": "009, 097, 122"
            },
            {
                "variable": "CAPTURED_HCCS_AFTER_GROUP",
                "title": "Captured HCCs (after applying Grouped HCCs)",
                "value": "009, 097, 122"
            },
            {
                "variable": "CAPTURED_RXCS",
                "title": "Captured RXCs",
                "value": ""
            },
            {
                "variable": "RAW_SCORE",
                "title": "Raw Score - SCORE_INFANT_PLATINUM",
                "value": 12.321
            },
            {
                "variable": "CSR_VARIANT_FACTOR",
                "title": "CSR Variant Factor",
                "value": 1.0
            },
            {
                "variable": "CSR_ADJUSTED_SCORE",
                "title": "CSR Adjusted Score - CSR_ADJUSTED_SCORE_INFANT_PLATINUM",
                "value": 12.321
            }
        ]
    }
}
```