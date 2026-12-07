# import httpx
import csv
import json
import time

import requests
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

# Submit a batch task
batch_url = f"{BATCH_RISKADJ_URL}/submit-batch-esrd"
request_parameters = {
    "payment_year": 2027,
    "model": "ESRD",
    "version": "v24",
    "release": "Initial",
    "dx_mappings": True
}

data = [
    ['ID','DOB','SEX','OREC','MODEL_SEGMENT','MCAID','ICD10'],
    ['MSJACOBS', '10/14/1940','F', 0, 'I3', 2, 'E08319,J440'],
    ['MRSHUMAN', '06/30/1954','M', 0, 'C7', 1, 'E089,J440,M0510']
]

with open('../test-data/input/ESRD_v24_2027_Initial.csv', 'w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerows(data)  # Writes all rows at once

# Open the file in binary read mode ('rb')
with open("../test-data/input/ESRD_v24_2027_Initial.csv", "rb") as file_to_upload:
    # Format the payload using the dictionary format: {"form_field_name": file_tuple}
    # The form field name must exactly match the variable name in your FastAPI path operation
    csv_files = {"file": ("ESRD_v24_2027_Initial.csv", file_to_upload, "text/csv")}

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
    print(f"Task ID: {task_id}")
else:
    print("Login failed:", response.text)
    exit(1)


# wait till task is complete
time.sleep(10)

# Query a batch job status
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

query_queue_url = f"{BATCH_RISKADJ_URL}/query-batch-queue"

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
    print(f"Response Body: {response.json()}")