import csv
import requests
import uuid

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

# Submit a batch Task for HHS-HCC Benefit Year 2025 ####################################################################
batch_url = f"{BATCH_RISKADJ_URL}/submit-batch-hhshcc"
benefit_year = 2025
request_parameters = {
    "benefit_year": benefit_year,
    "model": "HHS_HCC",
}
print("Submit a batch Task for HHS-HCC Benefit Year 2025")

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

# temporary task id used for temporary unique file creation
unique_id = str(uuid.uuid4())
with open(f'../test-data/input/HHS_HCC_{benefit_year}_{unique_id}.csv', 'w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerows(data_2026 if benefit_year == 2026 else data_2025)  # Writes all rows at once

# Open the file in binary read mode ('rb')
with open(f"../test-data/input/HHS_HCC_{benefit_year}_{unique_id}.csv", "rb") as file_to_upload:
    # Format the payload using the dictionary format: {"form_field_name": file_tuple}
    # The form field name must exactly match the variable name in your FastAPI path operation
    csv_files = {"file": (f"HHS_HCC_{benefit_year}_{unique_id}.csv", file_to_upload, "text/csv")}

    batch_headers = {
        "Authorization": f"Bearer {access_token}",
        "Accept": "application/json"
    }

    # Send the POST request
    response = requests.post(batch_url, params=request_parameters, files=csv_files, headers=batch_headers)

# Process the backend response
print(f"Status Code: {response.status_code}")
print(f"Response Body: {response.json()}")

task_id = "task-does-not-exist"
if response.status_code == 200:
    task_id = response.json()['task_id']
else:
    print("Login failed:", response.text)
    exit(1)

# Delete a temporary file after submitting a job
import os
try:
    os.remove(f'../test-data/input/HHS_HCC_{benefit_year}_{unique_id}.csv')
except FileNotFoundError:
    pass

# Submit a batch Task for HHS-HCC Benefit Year 2026 ####################################################################
benefit_year = 2026
request_parameters = {
    "benefit_year": benefit_year,
    "model": "HHS_HCC",
}
print("Submit a batch Task for HHS-HCC Benefit Year 2026")

# temporary task id used for temporary unique file creation
unique_id = "unique_id_for_temporary_file"
with open(f'../test-data/input/HHS_HCC_{benefit_year}_{unique_id}.csv', 'w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerows(data_2026 if benefit_year == 2026 else data_2025)  # Writes all rows at once

# Open the file in binary read mode ('rb')
with open(f"../test-data/input/HHS_HCC_{benefit_year}_{unique_id}.csv", "rb") as file_to_upload:
    # Format the payload using the dictionary format: {"form_field_name": file_tuple}
    # The form field name must exactly match the variable name in your FastAPI path operation
    csv_files = {"file": (f"HHS_HCC_{benefit_year}_{unique_id}.csv", file_to_upload, "text/csv")}

    batch_headers = {
        "Authorization": f"Bearer {access_token}",
        "Accept": "application/json"
    }

    # Send the POST request
    response = requests.post(batch_url, params=request_parameters, files=csv_files, headers=batch_headers)

# Process the backend response
print(f"Status Code: {response.status_code}")
print(f"Response Body: {response.json()}")

task_id = "task-does-not-exist"
if response.status_code == 200:
    task_id = response.json()['task_id']
else:
    print("Login failed:", response.text)
    exit(1)

# Delete a temporary file after submitting a job
try:
    os.remove(f'../test-data/input/HHS_HCC_{benefit_year}_{unique_id}.csv')
except FileNotFoundError:
    pass

# Query Batch Queue ####################################################################################################
query_queue_url = f"{BATCH_RISKADJ_URL}/query-batch-queue"

query_headers = {
    "Authorization": f"Bearer {access_token}",
    "Accept": "application/json"
}

response = requests.get(query_queue_url, headers=query_headers)
if response.status_code == 200:
    enqueued_task_status = response.json()['enqueued_task_status']
    enqueued_tasks = [] if len(enqueued_task_status) ==0 else [enqueued_id['id'] for enqueued_id in enqueued_task_status]
    scheduled_task_status = response.json()['scheduled_task_status']
    scheduled_tasks = [] if len(scheduled_task_status) ==0 else [scheduled_id['id'] for scheduled_id in scheduled_task_status]
    completed_task_status = response.json()['completed_task_status']
    completed_tasks = [] if len(completed_task_status) ==0 else [result_id['id'] for result_id in completed_task_status]
    print(f"'enqueued_tasks': {response.json()['enqueued_count']} - {enqueued_tasks}")
    print(f"'scheduled_tasks': {response.json()['scheduled_count']} - {scheduled_tasks}")
    print(f"'completed_tasks': {response.json()['completed_count']} - {completed_tasks}")
else:
    print("Login failed:", response.text)
    print(f"Response Body: {response.json()}")