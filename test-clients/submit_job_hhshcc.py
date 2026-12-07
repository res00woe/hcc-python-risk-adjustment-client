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
submit_job_url = f"{BATCH_RISKADJ_URL}/submit-job-hhshcc"
query_headers = {
    "Authorization": f"Bearer {access_token}",
    "Accept": "application/json"
}

# REFERENCES
# https://pro.acdis.org/sites/default/files/2021-01/HHS-HCC%20Diagnostic%20Classification.pdf

########################################################################################################################
# INFANT EXAMPLE
########################################################################################################################
request_infant_parameters = {
    "benefit_year": 2026,
    "model": "HHS_HCC",
    "id": "MEMBER777",
    "sex": 'M',
    "dob": "7/6/2026",
    "metal": "PLATINUM",
    # Hydrocephalus = severity level of 3
    # Premature with birth weight of 2,200 grams (with a severity level of 3)
    "icd10": "G910,P0718",
    "hcpcs": "",
    "ndc": ""
}

response = requests.post(submit_job_url, params=request_infant_parameters, headers=query_headers)
response.raise_for_status()
print(f"Status Code: {response.status_code}")
print(f"Member ID: {response.json()['results'].keys()}")
member_id = next(iter(response.json()['results']))
print(f"Keys: {response.json()['results'][member_id].keys()}")
for key in response.json()['results'][member_id]:
    print(f"{key}: {response.json()['results'][member_id][key]}")
    for item in response.json()['results'][member_id][key]:
        print(f"{item}")

########################################################################################################################
# CHILD EXAMPLE
########################################################################################################################
request_child_parameters = {
    "benefit_year": 2026,
    "model": "HHS_HCC",
    "id": "MEMBER888",
    "sex": 'F',
    "dob": "7/6/2014",
    "metal": "PLATINUM",
    # Autism
    # Seizure disorder
    # Fractured wrist = 0 (no HHS-HCC assigned)
    "icd10": "F840,G407,R561",
    "hcpcs": "",
    "ndc": ""
}

response = requests.post(submit_job_url, params=request_child_parameters, headers=query_headers)
response.raise_for_status()
print(f"Status Code: {response.status_code}")
print(f"Member ID: {response.json()['results'].keys()}")
member_id = next(iter(response.json()['results']))
print(f"Keys: {response.json()['results'][member_id].keys()}")
for key in response.json()['results'][member_id]:
    print(f"{key}: {response.json()['results'][member_id][key]}")
    for item in response.json()['results'][member_id][key]:
        print(f"{item}")

########################################################################################################################
# ADULT EXAMPLE
########################################################################################################################
request_adult_parameters = {
    "benefit_year": 2026,
    "model": "HHS_HCC",
    "id": "MEMBER999",
    "sex": 'F',
    "dob": "7/6/1963",
    "metal": "PLATINUM",
    # Diabetes Mellitus, Without Complications
    # Type 1 Diabetes Mellitus add-on for Diabetes
    # Inflammatory Bowel Disease
    # Opioid Dependence
    # Enrollment duration of 6 months
    # inflammatory bowel disease
    # Prescription drug coefficient for insulin
    "enrolduration": 6,
    "icd10": "E109,Z794,F1123,K50911",
    "hcpcs": "",
    "ndc": "72162223102,00002751017"
}

response = requests.post(submit_job_url, params=request_adult_parameters, headers=query_headers)
response.raise_for_status()
print(f"Status Code: {response.status_code}")
print(f"Member ID: {response.json()['results'].keys()}")
member_id = next(iter(response.json()['results']))
print(f"Keys: {response.json()['results'][member_id].keys()}")
for key in response.json()['results'][member_id]:
    print(f"{key}: {response.json()['results'][member_id][key]}")
    for item in response.json()['results'][member_id][key]:
        print(f"{item}")
# print(f"Demographics: {response.json()['results'][member_id]['demographics']}")
# print(f"Diseases: {response.json()['results'][member_id]['diseases']}")
# print(f"RXCs: {response.json()['results'][member_id]['rxcs']}")
# print(f"RXC-HCC Interactions: {response.json()['results'][member_id]['rxc_hccs']}")
# print(f"RXC-HCC Interactions: {response.json()['results'][member_id]['summaries']}")
