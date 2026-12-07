import csv
import time
import requests

from test_client_config import BATCH_RISKADJ_URL, oauth_email

# Access Token
url_token = f"{BATCH_RISKADJ_URL}/token"

response =  requests.post(url_token, data=oauth_email)
access_token = "undefined-access-token"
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

# Submit an HHS-HCC batch task (Benefit Year 2025)
# Define the FastAPI endpoint URL
batch_url = f"{BATCH_RISKADJ_URL}/submit-batch-hhshcc"
########################################################################################################################
request_parameters = {
    "benefit_year": 2025,
    "model": "HHS_HCC",
}
data_2025 = [
    ['ID', 'SEX', 'DOB', 'METAL', 'CSR_INDICATOR', 'ENROLDURATION', 'ICD10_LIST', 'HCPCS_LIST', 'NDC_LIST'],
    ['ADLT001', 'M', '10/14/1986', 'PLATINUM', 1, 8,'A021:5/23/2025,A072:5/23/2025,I8501:10/23/2025,K56690:2/3/2025,D67:2/3/2025,F19939:12/23/2025','','67546011112,0014399270'],
    ['ADLT002', 'M', '10/14/1980', 'SILVER', 3, 3,'B20,E089,F1120','J1815','65862005524,49702022613,00006307402,00049017001,00169406012'],
    ['ADLT003', 'M', '10/14/2002', 'BRONZE', 1, 12,'F322,J4521','','68788678301,00173071522'],
    ['CHLD001', 'M', '5/5/2021', 'SILVER', 3, 12,'E840,J410,Q984','',''],
    ['CHLD002', 'F', '5/5/2012', 'PLATINUM', 1, 12,'K282,C9150,D4621,F3481','',''],
    ['CHLD003', 'M', '5/5/2010', 'BRONZE', 1, 12,'E440,D571,J1520,I83205,Q791','',''],
    ['INFT001', 'F', '10/14/2025', 'PLATINUM', 1, 8,'C9100:5/23/2025,P910:5/23/2025,Q909:10/23/2025,C91Z0:2/3/2025','',''],
    ['INFT002', 'M', '5/5/2026', 'SILVER', 3, 3,'P0736,P0414,P2981','',''],
    ['INFT003', 'F', '5/5/2026', 'GOLD', 1, 12,'P0821,P5929','','']
]
########################################################################################################################

with open('../test-data/input/HHS_HCC_v08_2025_test.csv', 'w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerows(data_2025)  # Writes all rows at once

# Open the file in binary read mode ('rb')
with open("../test-data/input/HHS_HCC_v08_2025_test.csv", "rb") as file_to_upload:
    # Format the payload using the dictionary format: {"form_field_name": file_tuple}
    # The form field name must exactly match the variable name in your FastAPI path operation
    csv_files = {"file": ("HHS_HCC_v08_2025_test.csv", file_to_upload, "text/csv")}

    batch_headers = {
        "Authorization": f"Bearer {access_token}",
        "Accept": "application/json"
    }

    # Send the POST request
    response = requests.post(batch_url, params=request_parameters, files=csv_files, headers=batch_headers)

# Process the backend response
print(f"Status Code: {response.status_code}")
print(f"Response Body: {response.json()}")

task_id = "undefined-task-id"
if response.status_code == 200:
    task_id = response.json()['task_id']
else:
    print("Login failed:", response.text)
    exit(1)

# wait till task is complete
time.sleep(10)

# Query a batch job status
query_url = f"{BATCH_RISKADJ_URL}/query-batch/{task_id}?detail=true"

query_headers = {
    "Authorization": f"Bearer {access_token}",
    "Accept": "application/json"
}

query_params = {
    "task_id": task_id
}

# Send the GET request
response = requests.get(query_url)

# Process the backend response
print(f"Status Code: {response.status_code}")
print(f"Response Body: {response.json()}")

# Delete a temporary file after submitting a job
import os
try:
    os.remove(f'../test-data/input/HHS_HCC_v08_2025_test.csv')
except FileNotFoundError:
    pass

# Submit an HHS-HCC batch task (Benefit Year 2026)
########################################################################################################################
request_parameters = {
    "benefit_year": 2026,
    "model": "HHS_HCC",
}
data_2026 = [
    ['ID', 'SEX', 'DOB', 'METAL', 'CSR_INDICATOR', 'ENROLDURATION', 'ICD10_LIST', 'HCPCS_LIST', 'NDC_LIST'],
    ['ADLT001', 'M', '10/14/1986', 'PLATINUM', 1, 8,'A021:5/23/2026,A072:5/23/2026,I8501:10/23/2026,K56690:2/3/2026,D67:2/3/2026,F19939:12/23/2026','','67546011112,0014399270'],
    ['ADLT002', 'M', '10/14/1980', 'SILVER', 3, 3,'B20,E089,F1120','J1815','65862005524,49702022613,00006307402,00049017001,00169406012'],
    ['ADLT003', 'M', '10/14/2002', 'BRONZE', 1, 12,'F322,J4521','','68788678301,00173071522'],
    ['CHLD001', 'M', '5/5/2021', 'SILVER', 3, 12,'E840,J410,Q984','',''],
    ['CHLD002', 'F', '5/5/2012', 'PLATINUM', 1, 12,'K282,C9150,D4621,F3481','',''],
    ['CHLD003', 'M', '5/5/2010', 'BRONZE', 1, 12,'E440,D571,J1520,I83205,Q791','',''],
    ['INFT001', 'F', '10/14/2025', 'PLATINUM', 1, 8,'C9100:5/23/2026,P910:5/23/2026,Q909:10/23/2026,C91Z0:2/3/2026','',''],
    ['INFT002', 'M', '5/5/2026', 'SILVER', 3, 3,'P0736,P0414,P2981','',''],
    ['INFT003', 'F', '5/5/2026', 'GOLD', 1, 12,'P0821,P5929','','']
]
########################################################################################################################
with open('../test-data/input/HHS_HCC_v08_2026_test.csv', 'w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerows(data_2026)  # Writes all rows at once

# Open the file in binary read mode ('rb')
with open("../test-data/input/HHS_HCC_v08_2026_test.csv", "rb") as file_to_upload:
    # Format the payload using the dictionary format: {"form_field_name": file_tuple}
    # The form field name must exactly match the variable name in your FastAPI path operation
    csv_files = {"file": ("HHS_HCC_v08_2026_test.csv", file_to_upload, "text/csv")}

    batch_headers = {
        "Authorization": f"Bearer {access_token}",
        "Accept": "application/json"
    }

    # Send the POST request
    response = requests.post(batch_url, params=request_parameters, files=csv_files, headers=batch_headers)

# Process the backend response
print(f"Status Code: {response.status_code}")
print(f"Response Body: {response.json()}")

# Get the task ID
if response.status_code == 200:
    task_id = response.json()['task_id']
else:
    print("Login failed:", response.text)
    exit(1)

# wait till task is complete
time.sleep(10)

# Query a batch task status
# Define the FastAPI endpoint URL
query_url = f"{BATCH_RISKADJ_URL}/query-batch/{task_id}?detail=true"

query_headers = {
    "Authorization": f"Bearer {access_token}",
    "Accept": "application/json"
}

query_params = {
    "task_id": task_id
}

# Send the GET request
response = requests.get(query_url)

# Process the backend response
print(f"Status Code: {response.status_code}")
print(f"Response Body: {response.json()}")

# Delete a temporary file after submitting a job
try:
    os.remove(f'../test-data/input/HHS_HCC_v08_2026_test.csv')
except FileNotFoundError:
    pass