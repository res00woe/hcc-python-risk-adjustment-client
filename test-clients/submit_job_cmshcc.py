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

# https://www.csscoperations.com/api/files/cssc/m6_cbt%20cy2025%20risk%20adjustment%20and%20sample%20risk%20score%20calculations_final.pdf
# 2026 Risk Factor is Used!!! (CMS Sample is Based on 2025)
print("Mr. Carter Example: 2025 Risk Adjustment Methodology - Apply 2026 Coefficients")
submit_job_url = f"{BATCH_RISKADJ_URL}/submit-job-cmshcc"
request_parameters = {
    "payment_year": 2026,
    "model": "CMS_HCC",
    "version": "v28",
    "release": "Final",
    "id": "MR.CARTER",
    "sex": 'M',
    "dob": "12/6/1945",
    "model_segment": "CFA",
    # "orec": 0,
    "mcaid": 1,
    "icd10": "E089,J440",
    # "dx_mappings": False
}

query_headers = {
    "Authorization": f"Bearer {access_token}",
    "Accept": "application/json"
}

response = requests.post(submit_job_url, params=request_parameters, headers=query_headers)
# response.raise_for_status()
print(f"Status Code: {response.status_code}")
print(f"Response Body: {response.json()}")

if response.status_code == 200:
    print(f"Member ID: {response.json()['results'].keys()}")
    member_id = next(iter(response.json()['results']))
    print(f"Keys: {response.json()['results'][member_id].keys()}")
    for key in response.json()['results'][member_id]:
        # print(f"{key}: {response.json()['results'][member_id][key]}")
        print(f"{key}:")
        for item in response.json()['results'][member_id][key]:
            print(f"{item}")

demo_score = next((item['value'] for item in response.json()['results']['MR.CARTER']['summaries'] if item.get('variable') == 'DEMOGRAPHIC_FACTOR'), None)
assert demo_score == 0.789, "Wrong Demographics Risk Score!"
disease_score = next((item['value'] for item in response.json()['results']['MR.CARTER']['summaries'] if item.get('variable') == 'DISEASE_RELATIVE_FACTOR'), None)
assert disease_score == 0.576, "Wrong Diseases Risk Score!"
raw_score = next((item['value'] for item in response.json()['results']['MR.CARTER']['summaries'] if item.get('variable') == 'RAW_RISK_SCORE'), None)
assert raw_score == 1.365, "Wrong Raw Risk Score!"
normalization_factor = next((item['value'] for item in response.json()['results']['MR.CARTER']['summaries'] if item.get('variable') == 'NORMALIZATION_FACTOR'), None)
# 2026 Normalization Factor 1.067 is applied!!!
assert normalization_factor == 1.067, "Wrong Normalization Factor!"
normalized_risk_score = next((item['value'] for item in response.json()['results']['MR.CARTER']['summaries'] if item.get('variable') == 'NORMALIZED_RISK_SCORE'), None)
assert normalized_risk_score == 1.279, "Wrong Normalized Risk Score!"
payment_risk_score = next((item['value'] for item in response.json()['results']['MR.CARTER']['summaries'] if item.get('variable') == 'PAYMENT_RISK_SCORE'), None)
assert payment_risk_score == 1.204, "Wrong Payment Risk Score!"

# https://www.csscoperations.com/api/files/cssc/m7_2026%20calendar%20year%20updates%20and%20example%20risk%20score%20calculations%20v1.0%20508.pdf
print("Mr. Green Example: 2026 Risk Adjustment Methodology")
submit_job_url = f"{BATCH_RISKADJ_URL}/submit-job-cmshcc"
request_parameters = {
    "payment_year": 2026,
    "model": "CMS_HCC",
    "version": "v28",
    "release": "Final",
    "id": "MR.GREEN",
    "sex": 'M',
    "dob": "12/6/1945",
    # "model_segment": "CNA",
    # "orec": 0,
    # "mcaid": 0,
    "icd10": "M0510 J440",
    # "dx_mappings": False
}

query_headers = {
    "Authorization": f"Bearer {access_token}",
    "Accept": "application/json"
}

response = requests.post(submit_job_url, params=request_parameters, headers=query_headers)
# response.raise_for_status()
print(f"Status Code: {response.status_code}")
print(f"Response Body: {response.json()}")

if response.status_code == 200:
    print(f"Member ID: {response.json()['results'].keys()}")
    member_id = next(iter(response.json()['results']))
    print(f"Keys: {response.json()['results'][member_id].keys()}")
    for key in response.json()['results'][member_id]:
        # print(f"{key}: {response.json()['results'][member_id][key]}")
        print(f"{key}:")
        for item in response.json()['results'][member_id][key]:
            print(f"{item}")

demo_score = next((item['value'] for item in response.json()['results']['MR.GREEN']['summaries'] if item.get('variable') == 'DEMOGRAPHIC_FACTOR'), None)
assert demo_score == 0.571, "Wrong Demographics Risk Score!"
disease_score = next((item['value'] for item in response.json()['results']['MR.GREEN']['summaries'] if item.get('variable') == 'DISEASE_RELATIVE_FACTOR'), None)
assert disease_score == 0.936, "Wrong Diseases Risk Score!"
raw_score = next((item['value'] for item in response.json()['results']['MR.GREEN']['summaries'] if item.get('variable') == 'RAW_RISK_SCORE'), None)
assert raw_score == 1.507, "Wrong Raw Risk Score!"
normalized_risk_score = next((item['value'] for item in response.json()['results']['MR.GREEN']['summaries'] if item.get('variable') == 'NORMALIZED_RISK_SCORE'), None)
assert normalized_risk_score == 1.412, "Wrong Normalized Risk Score!"
payment_risk_score = next((item['value'] for item in response.json()['results']['MR.GREEN']['summaries'] if item.get('variable') == 'PAYMENT_RISK_SCORE'), None)
assert payment_risk_score == 1.329, "Wrong Payment Risk Score!"
