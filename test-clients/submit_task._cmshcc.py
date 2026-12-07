# import httpx
import csv
import json
import requests
import time
from datetime import datetime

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

token_headers = {
    "Authorization": f"Bearer {access_token}",
    "Accept": "application/json"
}

# Submit a CMS-HCC Batch Task for Non_PACE Model (V28) #################################################################
# Submit a batch task
batch_url = f"{BATCH_RISKADJ_URL}/submit-batch-cmshcc"
request_parameters = {
    "payment_year": 2027,
    "model": "CMS_HCC",
    "version": "v28",
    "release": "Initial",
    "dx_mappings": True
}

data = [
    ['ID','SEX','DOB','MODEL_SEGMENT','OREC','MCAID','ICD10'],
    ['MBR001','F','10/14/1958','CNA',0,0,'E0821,E0865,F323'],
    ['MBR001A','F','10/14/1968','CFD',1,1,''],
    ['MBR002','M','6/30/1956','CNA',0,0,'C50312,E1152,F0150,I70409'],
    ['MBR003','M','4/8/1959','CPA',1,1,'A3681,E1152,F332,I5020,J9509,T343'],
    ['MBR003INSA','M','4/8/1956','INS',0,0,'A3681,E1152,F332,I5020,J9509,T343'],
    ['MBR003INSB','M','4/8/1956','INS',0,1,'A3681,E1152,F332,I5020,J9509,T343'],
    ['MBR003INSC','M','4/8/1956','INS',1,0,'A3681,E1152,F332,I5020,J9509,T343'],
    ['MBR003INSD','M','4/8/1956','INS',1,1,'A3681,E1152,F332,I5020,J9509,T343'],
    ['MBR004','M','4/8/1960','NE',0,0,''],
    ['MBR004A','M','4/8/1960','NE',1,0,''],
    ['MBR004B','M','4/8/1960','NE',0,1,''],
    ['MBR005','M','4/8/1960','NE',1,1,''],
    ['MBR006','M','4/8/1960','SNP',0,0,''],
    ['MBR007','M','4/8/1960','SNP',1,0,''],
    ['MBR008','M','4/8/1960','SNP',0,1,''],
    ['MBR009','M','4/8/1960','SNP',1,1,'']
]

with open('../test-data/input/CMS_HCC_v28_2027_Initial.csv', 'w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerows(data)  # Writes all rows at once

# Open the file in binary read mode ('rb')
with open("../test-data/input/CMS_HCC_v28_2027_Initial.csv", "rb") as file_to_upload:
    # Format the payload using the dictionary format: {"form_field_name": file_tuple}
    # The form field name must exactly match the variable name in your FastAPI path operation
    csv_files = {"file": ("CMS_HCC_v28_2027_Initial.csv", file_to_upload, "text/csv")}

    batch_headers = {
        "Authorization": f"Bearer {access_token}",
        "Accept": "application/json"
    }

    # Send the POST request
    response = requests.post(batch_url, params=request_parameters, files=csv_files, headers=batch_headers)

# Process the backend response
print(f"Status Code: {response.status_code}")
print(f"Response Body: {response.json()}")

non_pace_task_id = "task-does-not-exist"
if response.status_code == 200:
    non_pace_task_id = response.json()['task_id']
else:
    print("Login failed:", response.text)
    exit(1)

# Submit a CMS-HCC Batch Task for PACE Model (V22) #####################################################################
# Same data used for Non-PACE Model
batch_url = f"{BATCH_RISKADJ_URL}/submit-batch-cmshcc"
request_parameters = {
    "payment_year": 2026,
    "model": "CMS_HCC",
    "version": "v22",
    "release": "Final",
    "dx_mappings": True
}

# Open the file in binary read mode ('rb')
with open("../test-data/input/CMS_HCC_v28_2027_Initial.csv", "rb") as file_to_upload:
    # Format the payload using the dictionary format: {"form_field_name": file_tuple}
    # The form field name must exactly match the variable name in your FastAPI path operation
    csv_files = {"file": ("CMS_HCC_v28_2027_Initial.csv", file_to_upload, "text/csv")}

    batch_headers = {
        "Authorization": f"Bearer {access_token}",
        "Accept": "application/json"
    }

    # Send the POST request
    response = requests.post(batch_url, params=request_parameters, files=csv_files, headers=batch_headers)

# Process the backend response
print(f"Status Code: {response.status_code}")
print(f"Response Body: {response.json()}")

pace_task_id = "task-does-not-exist"
if response.status_code == 200:
    non_pace_task_id = response.json()['task_id']
else:
    print("Login failed:", response.text)
    exit(1)

# Delete a temporary file after submitting a job
import os
try:
    os.remove(f'../test-data/input/CMS_HCC_v28_2027_Initial.csv.csv')
except FileNotFoundError:
    pass

# Query All Tasks ######################################################################################################
query_queue_url = f"{BATCH_RISKADJ_URL}/query-batch-queue"

response = requests.get(query_queue_url, headers=token_headers)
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
    print(f"Response Body: {response.json()}")

# Query the First Task ID ##############################################################################################
# define your query parameters in a dictionary
query_params = {
    "detail": True
}

# wait till task is complete
time.sleep(10)

query_queue_url = f"{BATCH_RISKADJ_URL}/query-batch/{non_pace_task_id}"
response = requests.get(query_queue_url, params=query_params, headers=token_headers)
print(f"Status Code: {response.status_code}")
# if response.status_code == 200:
#     print(f"Response Body: {response.json()}")
# Response Body: {'detail': 'Task ID does not exist, already expired, or is currently mid-execution.'}
print(f"Response Body: {response.json()}")