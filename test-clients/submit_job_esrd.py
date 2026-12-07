import csv
import json
import requests
from datetime import datetime

from test_client_config import BATCH_RISKADJ_URL, oauth_email

# Access Token
url_token = f"{BATCH_RISKADJ_URL}/token"

response =  requests.post(url_token, data=oauth_email)
access_token = "not-defined-yet"
if response.status_code == 200:
    # access_token = response.json()["access_token"]
    # token_type = response.json()["token_type"]
    token_data = response.json()
    print("Access Token:", token_data["access_token"])
    access_token = token_data["access_token"]
    print("Token Type:", token_data["token_type"])
else:
    print("Login failed:", response.text)
    exit(1)

# Submit a CMS-HCC real-time task
submit_job_url = f"{BATCH_RISKADJ_URL}/submit-job-esrd"
print("2026 ESRD v24 Ms. Jacobs Test Case - Institution, Full-Dual")
request_parameters = {
    "payment_year": 2026,
    "model": "ESRD",
    "version": "v24",
    "release": "Final",
    "id": "MSJACOBS",
    "sex": 'F',
    "dob": "10/6/1940",
    "model_segment": "I3",
    "orec": 0,
    "mcaid": 2,
    "icd10": "E08319,J440",
    "dx_mappings": True
}

query_headers = {
    "Authorization": f"Bearer {access_token}",
    "Accept": "application/json"
}

response = requests.post(submit_job_url, params=request_parameters, headers=query_headers)
# response.raise_for_status()
print(f"Status Code: {response.status_code}")
print(f"Response Body: {response.json()}")
raw_score = next((item['value'] for item in response.json()['results']['MSJACOBS']['summaries'] if item.get('variable') == 'RAW_RISK_SCORE'), None)
assert raw_score == 0.851, "Wrong Raw Risk Score!"
normalization_factor = next((item['value'] for item in response.json()['results']['MSJACOBS']['summaries'] if item.get('variable') == 'NORMALIZATION_FACTOR'), None)
assert normalization_factor == 1.062, "Wrong Raw Risk Score!"   # PY 2026: 2023 CMS-HCC ESRD Dialysis Model: 1.062

print("2027 ESRD v24 Ms. Jacobs Test Case - Institution, Full-Dual")
request_parameters = {
    "payment_year": 2027,
    "model": "ESRD",
    "version": "v24",
    "release": "Initial",
    "id": "MSJACOBS",
    "sex": 'F',
    "dob": "10/6/1940",
    "model_segment": "I3",
    "orec": 0,
    "mcaid": 2,
    "icd10": "E08319,J440"
}

response = requests.post(submit_job_url, params=request_parameters, headers=query_headers)
# response.raise_for_status()
print(f"Status Code: {response.status_code}")
print(f"Response Body: {response.json()}")
raw_score = next((item['value'] for item in response.json()['results']['MSJACOBS']['summaries'] if item.get('variable') == 'RAW_RISK_SCORE'), None)
assert raw_score == 0.851, "Wrong Raw Risk Score!"
normalization_factor = next((item['value'] for item in response.json()['results']['MSJACOBS']['summaries'] if item.get('variable') == 'NORMALIZATION_FACTOR'), None)
assert normalization_factor == 1.072, "Wrong Raw Risk Score!" # PY 2027: 2023 ESRD Dialysis CMS-HCC Model: 1.072

print("2027 ESRD v24 Ms. Jacobs Test Case - Institution - Grant Duration, Full-Dual")
request_parameters = {
    "payment_year": 2027,
    "model": "ESRD",
    "version": "v24",
    "release": "Initial",
    "id": "MSJACOBS",
    "sex": 'F',
    "dob": "10/6/1940",
    "model_segment": "I6",  # Institutional Post Graft 4-9 (ESRD) Partial Dual
    "orec": 0,
    "mcaid": 1,
    "icd10": ""
}
# FGI_GE65_DUR4_9_ND_PBD, LTI_GE65
response = requests.post(submit_job_url, params=request_parameters, headers=query_headers)
# response.raise_for_status()
print(f"Status Code: {response.status_code}")
print(f"Response Body: {response.json()}")
grant_duration = next((item['value'] for item in response.json()['results']['MSJACOBS']['demographics'] if item.get('variable') == 'FGI_GE65_DUR4_9_ND_PBD'), None)
assert grant_duration is not None, "No FGI_GE65_DUR4_9_ND_PBD variable!"
grant_duration = next((item['value'] for item in response.json()['results']['MSJACOBS']['demographics'] if item.get('variable') == 'FGI_PBD_GE65_flag'), None)
assert grant_duration is not None, "No FGI_PBD_GE65_flag variable!"
raw_score = next((item['value'] for item in response.json()['results']['MSJACOBS']['summaries'] if item.get('variable') == 'RAW_RISK_SCORE'), None)
assert raw_score ==3.261, "Wrong Raw Risk Score!"
normalization_factor = next((item['value'] for item in response.json()['results']['MSJACOBS']['summaries'] if item.get('variable') == 'NORMALIZATION_FACTOR'), None)
assert normalization_factor == 1.119, "Wrong Raw Risk Score!" # PY 2027: 2023 ESRD Functioning Graft CMS-HCC Model 1.119

print("2026 Final ESRD v24 Mr. Shuman Test Case")
request_parameters = {
    "payment_year": 2026,
    "model": "ESRD",
    "version": "v24",
    "release": "Final",
    "id": "MR.SHUMAN",
    "sex": 'M',
    "dob": "6/16/1954",
    "model_segment": "C7",
    "orec": 0,
    "mcaid": 1,
    "icd10": "E089,J440,M0510"
}

response = requests.post(submit_job_url, params=request_parameters, headers=query_headers)
# response.raise_for_status()
print(f"Status Code: {response.status_code}")
print(f"Response Body: {response.json()}")
raw_score = next((item['value'] for item in response.json()['results']['MR.SHUMAN']['summaries'] if item.get('variable') == 'RAW_RISK_SCORE'), None)
assert raw_score == 2.203, "Wrong Raw Risk Score!"
normalization_factor = next((item['value'] for item in response.json()['results']['MR.SHUMAN']['summaries'] if item.get('variable') == 'NORMALIZATION_FACTOR'), None)
assert normalization_factor == 1.104, "Wrong Raw Risk Score!"   # PY 2026: 2023 CMS-HCC ESRD Functioning Graft Model: 1.104

print("2027 Initial ESRD v24 Mr. Shuman Test Case")
request_parameters = {
    "payment_year": 2027,
    "model": "ESRD",
    "version": "v24",
    "release": "Initial",
    "id": "MR.SHUMAN",
    "sex": 'M',
    "dob": "6/16/1954",
    "model_segment": "C7",
    "orec": 0,
    "mcaid": 1,
    "icd10": "E089,J440,M0510"
}

response = requests.post(submit_job_url, params=request_parameters, headers=query_headers)
# response.raise_for_status()
print(f"Status Code: {response.status_code}")
print(f"Response Body: {response.json()}")
raw_score = next((item['value'] for item in response.json()['results']['MR.SHUMAN']['summaries'] if item.get('variable') == 'RAW_RISK_SCORE'), None)
assert raw_score == 2.203, "Wrong Raw Risk Score!"
normalization_factor = next((item['value'] for item in response.json()['results']['MR.SHUMAN']['summaries'] if item.get('variable') == 'NORMALIZATION_FACTOR'), None)
assert normalization_factor == 1.119, "Wrong Raw Risk Score!"   # PY 2027: 2023 ESRD Functioning Graft CMS-HCC Model: 1.119
print("2027 ESRD v24 Mr. Shuman Test Case")
request_parameters = {
    "payment_year": 2027,
    "model": "ESRD",
    "version": "v24",
    "release": "Initial",
    "id": "MR.SHUMAN",
    "sex": 'M',
    "dob": "6/16/1954",
    "model_segment": "C7",
    "orec": 0,
    "mcaid": 1,
    "icd10": "E089,J440,M0510"
}

response = requests.post(submit_job_url, params=request_parameters, headers=query_headers)
# response.raise_for_status()
print(f"Status Code: {response.status_code}")
print(f"Response Body: {response.json()}")
raw_score = next((item['value'] for item in response.json()['results']['MR.SHUMAN']['summaries'] if item.get('variable') == 'RAW_RISK_SCORE'), None)
assert raw_score == 2.203, "Wrong Raw Risk Score!"
normalization_factor = next((item['value'] for item in response.json()['results']['MR.SHUMAN']['summaries'] if item.get('variable') == 'NORMALIZATION_FACTOR'), None)
assert normalization_factor == 1.119, "Wrong Raw Risk Score!"   # PY 2027: 2023 ESRD Functioning Graft CMS-HCC Model: 1.119

print("2027 ESRD v24 Non-PACE Mr. Shuman Test Case: ESRD Functional Graft, I6 - Institutional Post Graft 4-9 (ESRD) Partial Dual ")
request_parameters = {
    "payment_year": 2027,
    "model": "ESRD",
    "version": "v24",
    "release": "Initial",
    "id": "MR.SHUMAN",
    "sex": 'M',
    "dob": "6/16/1950",
    "model_segment": "I6",
    "orec": 0,
    "mcaid": 1,
    "icd10": "E089"
}

response = requests.post(submit_job_url, params=request_parameters, headers=query_headers)
# response.raise_for_status()
print(f"Status Code: {response.status_code}")
print(f"Response Body: {response.json()}")
demo = next((item['value'] for item in response.json()['results']['MR.SHUMAN']['demographics'] if item.get('variable') == 'FGI_GE65_DUR4_9_ND_PBD'), None)
assert demo is not None, "Not Found 'FGI_GE65_DUR4_9_ND_PBD' variable!"
raw_score = next((item['value'] for item in response.json()['results']['MR.SHUMAN']['summaries'] if item.get('variable') == 'RAW_RISK_SCORE'), None)
assert raw_score == 3.215, "Wrong Raw Risk Score!"
normalization_factor = next((item['value'] for item in response.json()['results']['MR.SHUMAN']['summaries'] if item.get('variable') == 'NORMALIZATION_FACTOR'), None)
assert normalization_factor == 1.119, "Wrong Raw Risk Score!"   # PY 2027: 2023 ESRD Functioning Graft CMS-HCC Model: 1.119

print("2027 ESRD v21 PACE Mr. Shuman Test Case: ESRD Functional Graft, PY - PACE Community Post Graft 10+ (ESRD) Partial Dual")
request_parameters = {
    "payment_year": 2027,
    "model": "ESRD",
    "version": "v21",
    "release": "Initial",
    "id": "MR.SHUMAN",
    "sex": 'M',
    "dob": "6/16/1954",
    "model_segment": "PY",
    "orec": 0,
    "mcaid": 1,
    "icd10": "E089,J440,M0510"
}

response = requests.post(submit_job_url, params=request_parameters, headers=query_headers)
# response.raise_for_status()
print(f"Status Code: {response.status_code}")
print(f"Response Body: {response.json()}")
demo = next((item['value'] for item in response.json()['results']['MR.SHUMAN']['demographics'] if item.get('variable') == 'DUR10PL_GE65'), None)
assert demo is None, "Should Not Exist 'DUR10PL_GE65' variable!"
raw_score = next((item['value'] for item in response.json()['results']['MR.SHUMAN']['summaries'] if item.get('variable') == 'RAW_RISK_SCORE'), None)
assert raw_score == 2.044, "Wrong Raw Risk Score!"
normalization_factor = next((item['value'] for item in response.json()['results']['MR.SHUMAN']['summaries'] if item.get('variable') == 'NORMALIZATION_FACTOR'), None)
assert normalization_factor == 1.209, "Wrong Raw Risk Score!"   # PY2027: 2019 ESRD Functioning Graft CMS-HCC Model: 1.209

print("2027 ESRD v21 PACE Mr. Shuman Test Case: ESRD Functional Graft, PY - PACE Community Post Graft 10+ (ESRD) Partial Dual ")
request_parameters = {
    "payment_year": 2027,
    "model": "ESRD",
    "version": "v21",
    "release": "Initial",
    "id": "MR.SHUMAN",
    "sex": 'M',
    "dob": "6/16/1954",
    "model_segment": "PY",
    "orec": 0,
    "mcaid": 1,
    "icd10": "E089,J440,M0510"
}

response = requests.post(submit_job_url, params=request_parameters, headers=query_headers)
# response.raise_for_status()
print(f"Status Code: {response.status_code}")
print(f"Response Body: {response.json()}")
demo = next((item['value'] for item in response.json()['results']['MR.SHUMAN']['demographics'] if item.get('variable') == 'DUR10PL_GE65'), None)
assert demo is None, "Not Exist 'DUR10PL_GE65' variable!"
raw_score = next((item['value'] for item in response.json()['results']['MR.SHUMAN']['summaries'] if item.get('variable') == 'RAW_RISK_SCORE'), None)
assert raw_score == 2.044, "Wrong Raw Risk Score!"
normalization_factor = next((item['value'] for item in response.json()['results']['MR.SHUMAN']['summaries'] if item.get('variable') == 'NORMALIZATION_FACTOR'), None)
assert normalization_factor == 1.209, "Wrong Raw Risk Score!"   # PY2027: 2019 ESRD Functioning Graft CMS-HCC Model: 1.209

# New Enrollee Model Segment PB
request_parameters = {
    "payment_year": 2027,
    "model": "ESRD",
    "version": "v21",
    "release": "Initial",
    "id": "NEDIAPB",
    "sex": 'F',
    "dob": "6/16/1960",
    "model_segment": "PB",
    "orec": 0,
    "mcaid": 1,
    "icd10": ""
}

response = requests.post(submit_job_url, params=request_parameters, headers=query_headers)
# response.raise_for_status()
print(f"Status Code: {response.status_code}")
print(f"Response Body: {response.json()}")
demo_var = next((item['variable'] for item in response.json()['results']['NEDIAPB']['demographics']), None)
assert demo_var != "MCAID_NORIGDIS_NEF65_69", f"Wrong Demographic Variable 'MCAID_NORIGDIS_NEF65_69'"
raw_score = next((item['value'] for item in response.json()['results']['NEDIAPB']['summaries'] if item.get('variable') == 'RAW_RISK_SCORE'), None)
assert raw_score == 1.212, "Wrong Raw Risk Score!"
normalization_factor = next((item['value'] for item in response.json()['results']['NEDIAPB']['summaries'] if item.get('variable') == 'NORMALIZATION_FACTOR'), None)
assert normalization_factor == 1.209, "Wrong Raw Risk Score!"   # PY2027: 2019 ESRD Functioning Graft CMS-HCC Model: 1.209

# New Enrollee Model Segment PD
request_parameters = {
    "payment_year": 2026,
    "model": "ESRD",
    "version": "v21",
    "release": "Final",
    "id": "NEDIAPB",
    "sex": 'F',
    "dob": "6/16/1960",
    "model_segment": "PH",
    "orec": 0,
    "mcaid": 1,
    "icd10": ""
}

response = requests.post(submit_job_url, params=request_parameters, headers=query_headers)
# response.raise_for_status()
print(f"Status Code: {response.status_code}")
print(f"Response Body: {response.json()}")
demo_var = next((item['variable'] for item in response.json()['results']['NEDIAPB']['demographics']), None)
assert demo_var != "MCAID_NORIGDIS_NEF65_69", f"Wrong Demographic Variable 'MCAID_NORIGDIS_NEF65_69'"
raw_score = next((item['value'] for item in response.json()['results']['NEDIAPB']['summaries'] if item.get('variable') == 'RAW_RISK_SCORE'), None)
assert raw_score == 1.212, "Wrong Raw Risk Score!"
normalization_factor = next((item['value'] for item in response.json()['results']['NEDIAPB']['summaries'] if item.get('variable') == 'NORMALIZATION_FACTOR'), None)
assert normalization_factor == 1.203, "Wrong Raw Risk Score!"   # PY2027: 2019 ESRD Functioning Graft CMS-HCC Model: 1.209

# Error Condition - v21 (PACE) does not take Non-PACE model segment E2
request_parameters = {
    "payment_year": 2027,
    "model": "ESRD",
    "version": "v21",
    "release": "Initial",
    "id": "NEDIAPB",
    "sex": 'F',
    "dob": "6/16/1960",
    "model_segment": "E2",
    "orec": 0,
    "mcaid": 1,
    "icd10": ""
}

response = requests.post(submit_job_url, params=request_parameters, headers=query_headers)
# response.raise_for_status()
print(f"Status Code: {response.status_code}")
print(f"Response Body: {response.json()}")
error_list = next((item for item in json.loads(response.json()['results'])), None)
assert len(error_list) > 0, "Expected Error Condition!"

# Error Condition - v24 (Non-PACE) does not take PACE model segment P2
request_parameters = {
    "payment_year": 2026,
    "model": "ESRD",
    "version": "v24",
    "release": "Final",
    "id": "NEDIAPB",
    "sex": 'F',
    "dob": "6/16/1960",
    "model_segment": "P2",
    "orec": 0,
    "mcaid": 1,
    "icd10": ""
}

response = requests.post(submit_job_url, params=request_parameters, headers=query_headers)
# response.raise_for_status()
print(f"Status Code: {response.status_code}")
print(f"Response Body: {response.json()}")
error_list = next((item for item in json.loads(response.json()['results'])), None)
assert len(error_list) > 0, "Expected Error Condition!"

# Demographics: 68-year-old female, living in the community, Non-Dual (no Medicaid).
# Entitlement History: Originally entitled to Medicare due to age (OREC = 0).
# Transplant Timeline: Received a kidney transplant in January; we are calculating her score for May (Month 5 post-transplant, placing her in the 4–9 month G1 window).
# Documented Base-Year Conditions:
# 	• Congestive Heart Failure (HCC 85)
# 	• Diabetes without Complication (HCC 19)

request_parameters = {
    "payment_year": 2027,
    "model": "ESRD",
    "version": "v24",
    "release": "Initial",
    "id": "NEDIAPB",
    "sex": 'F',
    "dob": "6/16/1957",
    "model_segment": "C7",
    "orec": 0,
    "mcaid": 0,
    "icd10": "E089,I0981"
}

response = requests.post(submit_job_url, params=request_parameters, headers=query_headers)
# response.raise_for_status()
print(f"Status Code: {response.status_code}")
print(f"Response Body: {response.json()}")