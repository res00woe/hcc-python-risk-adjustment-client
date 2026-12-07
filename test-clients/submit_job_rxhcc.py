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

# Submit an HHS-HCC real-time task
submit_job_url = f"{BATCH_RISKADJ_URL}/submit-job-rxhcc"
query_headers = {
    "Authorization": f"Bearer {access_token}",
    "Accept": "application/json"
}

########################################################################################################################
# RxHCC Non_PACE_MAPD_PDP EXAMPLE
########################################################################################################################
request_parameters = {
    "payment_year": 2026,
    "model": "RxHCC",
    "version": "Non_PACE_MAPD",
    "release": "Final",
    "id": "MEMBER777",
    "sex": 'F',
    "dob": "12/6/1955",
    "model_segment": "R1",
    # "orec": 0,
    # "esrd": 0,
    # "low_income": 0,
    # A3681 - 186, E1152 - 30, F332 - 132
    "icd10": "a3681,e1152 f332 i5020,J9509 T343",
    "dx_mappings": True
}

response = requests.post(submit_job_url, params=request_parameters, headers=query_headers)
print(f"Status Code: {response.status_code}")
print(f"Response JSON: {response.json()}")
# response.raise_for_status()
if response.status_code == 200:
    print(f"Member ID: {response.json()['results'].keys()}")
    member_id = next(iter(response.json()['results']))
    print(f"Keys: {response.json()['results'][member_id].keys()}")
    for key in response.json()['results'][member_id]:
        # print(f"{key}: {response.json()['results'][member_id][key]}")
        print(f"{key}:")
        for item in response.json()['results'][member_id][key]:
            print(f"\t{item}")

# Non-Aged and Depression Interaction (only Institutional)
request_parameters = {
    "payment_year": 2026,
    "model": "RxHCC",
    "version": "Non_PACE_PDP",
    "release": "Final",
    "id": "MEMBER777",
    "sex": 'F',
    "dob": "12/6/1955",
    "model_segment": "I2",
    "orec": 1,
    "esrd": 0,
    "low_income": 0,
    # A3681 - 186, E1152 - 30, F332 - 132
    "icd10": "a3681,e1152 f332 i5020,J9509 T343"
}

response = requests.post(submit_job_url, params=request_parameters, headers=query_headers)
print(f"Status Code: {response.status_code}")
print(f"Response JSON: {response.json()}")
# response.raise_for_status()
if response.status_code == 200:
    print(f"Member ID: {response.json()['results'].keys()}")
    member_id = next(iter(response.json()['results']))
    print(f"Keys: {response.json()['results'][member_id].keys()}")
    for key in response.json()['results'][member_id]:
        # print(f"{key}: {response.json()['results'][member_id][key]}")
        print(f"{key}:")
        for item in response.json()['results'][member_id][key]:
            print(f"{item}")

# Non_PACE_PDP - R2 Community Non-Low Income
request_parameters = {
    "payment_year": 2027,
    "model": "RxHCC",
    "version": "Non_PACE_PDP",
    "release": "Initial",
    "id": "MEMBER777",
    "sex": 'F',
    "dob": "12/6/1955",
    "model_segment": "R2",
    "orec": 1,  # only for new enrollee, overwritten by model_segment
    "esrd": 0,  # only for new enrollee, overwritten by model_segment
    "low_income": 0, # only for continuing enrollee, overwritten by model_segment
    # A3681 - 186, E1152 - 30, F332 - 132
    "icd10": "a3681,e1152 f332 i5020,J9509 T343"
}
response = requests.post(submit_job_url, params=request_parameters, headers=query_headers)
print(f"Status Code: {response.status_code}")
print(f"Response JSON: {response.json()}")
# response.raise_for_status()
if response.status_code == 200:
    print(f"Member ID: {response.json()['results'].keys()}")
    member_id = next(iter(response.json()['results']))
    print(f"Keys: {response.json()['results'][member_id].keys()}")
    for key in response.json()['results'][member_id]:
        # print(f"{key}: {response.json()['results'][member_id][key]}")
        print(f"{key}:")
        for item in response.json()['results'][member_id][key]:
            print(f"{item}")

# Non_PACE_PDP - I2: Institutional Continuing Enrollee PDP
request_parameters = {
    "payment_year": 2027,
    "model": "RxHCC",
    "version": "Non_PACE_PDP",
    "release": "Initial",
    "id": "MEMBER777",
    "sex": 'F',
    "dob": "12/6/1955",
    "model_segment": "I2",
    "orec": 1,
    "esrd": 0,
    "low_income": 0
    # A3681 - 186, E1152 - 30, F332 - 132
}
response = requests.post(submit_job_url, params=request_parameters, headers=query_headers)
print(f"Status Code: {response.status_code}")
print(f"Response JSON: {response.json()}")
# response.raise_for_status()
if response.status_code == 200:
    print(f"Member ID: {response.json()['results'].keys()}")
    member_id = next(iter(response.json()['results']))
    print(f"Keys: {response.json()['results'][member_id].keys()}")
    for key in response.json()['results'][member_id]:
        # print(f"{key}: {response.json()['results'][member_id][key]}")
        print(f"{key}:")
        for item in response.json()['results'][member_id][key]:
            print(f"{item}")

# PACE
request_parameters = {
    "payment_year": 2026,
    "model": "RxHCC",
    "version": "PACE",
    "release": "Final",
    "id": "MEMBER777",
    "sex": 'F',
    "dob": "12/6/1955",
    "model_segment": "P3",
    "orec": 0,
    "esrd": 0,
    "low_income": 0,
    # A3681 - 186, E1152 - 30, F332 - 132
    "icd10": "a3681,e1152 f332 i5020,J9509 T343"
}

response = requests.post(submit_job_url, params=request_parameters, headers=query_headers)
print(f"Status Code: {response.status_code}")
print(f"Response JSON: {response.json()}")
# response.raise_for_status()
if response.status_code == 200:
    print(f"Member ID: {response.json()['results'].keys()}")
    member_id = next(iter(response.json()['results']))
    print(f"Keys: {response.json()['results'][member_id].keys()}")
    for key in response.json()['results'][member_id]:
        # print(f"{key}: {response.json()['results'][member_id][key]}")
        print(f"{key}:")
        for item in response.json()['results'][member_id][key]:
            print(f"{item}")

# New Enrollee Test Data
request_parameters = {
    "payment_year": 2026,
    "model": "RxHCC",
    "version": "Non_PACE_MAPD",
    "release": "Final",
    "id": "MEMBER777",
    "sex": 'F',
    "dob": "12/6/1965",
    "model_segment": "N1",
    "orec": 0,
    "esrd": 0,
    "low_income": 0,
    # A3681 - 186, E1152 - 30, F332 - 132
    "icd10": "a3681,e1152 f332 i5020,J9509 T343"
}

response = requests.post(submit_job_url, params=request_parameters, headers=query_headers)
print(f"Status Code: {response.status_code}")
print(f"Response JSON: {response.json()}")
# response.raise_for_status()
if response.status_code == 200:
    print(f"Member ID: {response.json()['results'].keys()}")
    member_id = next(iter(response.json()['results']))
    print(f"Keys: {response.json()['results'][member_id].keys()}")
    for key in response.json()['results'][member_id]:
        # print(f"{key}: {response.json()['results'][member_id][key]}")
        print(f"{key}:")
        for item in response.json()['results'][member_id][key]:
            print(f"{item}")

## print(f"Demographics: {response.json()['results'][member_id]['demographics']}")
# print(f"Diseases: {response.json()['results'][member_id]['diseases']}")
# print(f"RXCs: {response.json()['results'][member_id]['rxcs']}")
# print(f"RXC-HCC Interactions: {response.json()['results'][member_id]['rxc_hccs']}")
# print(f"RXC-HCC Interactions: {response.json()['results'][member_id]['summaries']}")

# https://www.csscoperations.com/api/files/cssc/m6_cbt%20cy2025%20risk%20adjustment%20and%20sample%20risk%20score%20calculations_final.pdf
# 2026 Risk Factor is Used!!! (CMS Sample is Based on 2025)
print("Mr. Daniels Example: 2025 Risk Adjustment Methodology")
request_parameters = {
    "payment_year": 2026,
    "model": "RxHCC",
    "version": "PACE",
    "release": "Final",
    "id": "MR.DANIELS",
    "sex": 'M',
    "dob": "12/6/1955",
    "model_segment": "P7",
    "orec": 0,
    "esrd": 0,
    "low_income": 0,
    "icd10": "C031,D812"
}

response = requests.post(submit_job_url, params=request_parameters, headers=query_headers)
print(f"Status Code: {response.status_code}")
print(f"Response JSON: {response.json()}")
if response.status_code == 200:
    print(f"Member ID: {response.json()['results'].keys()}")
    member_id = next(iter(response.json()['results']))
    print(f"Keys: {response.json()['results'][member_id].keys()}")
    for key in response.json()['results'][member_id]:
        # print(f"{key}: {response.json()['results'][member_id][key]}")
        print(f"{key}:")
        for item in response.json()['results'][member_id][key]:
            print(f"{item}")
demo_score = next((item['value'] for item in response.json()['results']['MR.DANIELS']['summaries'] if item.get('variable') == 'DEMOGRAPHIC_FACTOR'), None)
assert demo_score == 0.144, "Wrong Demographics Risk Score!"
disease_score = next((item['value'] for item in response.json()['results']['MR.DANIELS']['summaries'] if item.get('variable') == 'DISEASE_RELATIVE_FACTOR'), None)
assert disease_score == 1.067, "Wrong Diseases Risk Score!"
raw_score = next((item['value'] for item in response.json()['results']['MR.DANIELS']['summaries'] if item.get('variable') == 'RAW_RISK_SCORE'), None)
assert raw_score == 1.211, "Wrong Raw Risk Score!"
normalized_risk_score = next((item['value'] for item in response.json()['results']['MR.DANIELS']['summaries'] if item.get('variable') == 'NORMALIZED_RISK_SCORE'), None)
assert normalized_risk_score == 1.007, "Wrong Normalized Risk Score!"
normalization_factor = next((item['value'] for item in response.json()['results']['MR.DANIELS']['summaries'] if item.get('variable') == 'NORMALIZATION_FACTOR'), None)
assert normalization_factor == 1.202, "Wrong Normalization Factor!"
payment_risk_score = next((item['value'] for item in response.json()['results']['MR.DANIELS']['summaries'] if item.get('variable') == 'PAYMENT_RISK_SCORE'), None)
assert payment_risk_score is None, "Wrong Payment Risk Score!"

# https://www.csscoperations.com/api/files/cssc/m7_2026%20calendar%20year%20updates%20and%20example%20risk%20score%20calculations%20v1.0%20508.pdf
print("Ms. Young Example: 2026 Risk Adjustment Methodology - Apply 2026 Coefficients")
request_parameters = {
    "payment_year": 2026,
    "model": "RxHCC",
    "version": "Non_PACE_MAPD",
    "release": "Final",
    "id": "MS.YOUNG",
    "sex": 'F',
    "dob": "12/6/1960",
    "model_segment": "N1",
    "orec": 0,
    "esrd": 0,
    "low_income": 0,
    "icd10": ""
}

response = requests.post(submit_job_url, params=request_parameters, headers=query_headers)
print(f"Status Code: {response.status_code}")
print(f"Response JSON: {response.json()}")
if response.status_code == 200:
    print(f"Member ID: {response.json()['results'].keys()}")
    member_id = next(iter(response.json()['results']))
    print(f"Keys: {response.json()['results'][member_id].keys()}")
    for key in response.json()['results'][member_id]:
        # print(f"{key}: {response.json()['results'][member_id][key]}")
        print(f"{key}:")
        for item in response.json()['results'][member_id][key]:
            print(f"{item}")
demo_score = next((item['value'] for item in response.json()['results']['MS.YOUNG']['summaries'] if item.get('variable') == 'DEMOGRAPHIC_FACTOR'), None)
assert demo_score == 0.388, "Wrong Demographics Risk Score!"
disease_score = next((item['value'] for item in response.json()['results']['MS.YOUNG']['summaries'] if item.get('variable') == 'DISEASE_RELATIVE_FACTOR'), None)
assert disease_score is None, "Wrong Diseases Risk Score!"
raw_score = next((item['value'] for item in response.json()['results']['MS.YOUNG']['summaries'] if item.get('variable') == 'RAW_RISK_SCORE'), None)
assert raw_score == 0.388, "Wrong Raw Risk Score!"
normalized_risk_score = next((item['value'] for item in response.json()['results']['MS.YOUNG']['summaries'] if item.get('variable') == 'NORMALIZED_RISK_SCORE'), None)
assert normalized_risk_score == 0.325, "Wrong Normalized Risk Score!"
normalization_factor = next((item['value'] for item in response.json()['results']['MS.YOUNG']['summaries'] if item.get('variable') == 'NORMALIZATION_FACTOR'), None)
assert normalization_factor == 1.194, "Wrong Normalization Factor!"
payment_risk_score = next((item['value'] for item in response.json()['results']['MS.YOUNG']['summaries'] if item.get('variable') == 'PAYMENT_RISK_SCORE'), None)
assert payment_risk_score is None, "Wrong Payment Risk Score!"