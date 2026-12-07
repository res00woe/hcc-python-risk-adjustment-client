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

# Submit a batch task
batch_url = f"{BATCH_RISKADJ_URL}/submit-batch-cmshcc"
########################################################################################################################
request_parameters = {
    "payment_year": 2026,
    "model": "CMS_HCC",
    "version": "v28",
    "release": "Final",
    "enqueue_task": True,
    "eta": 1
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
########################################################################################################################

with open('../test-data/input/CMS_HCC_v28_2026_Final.csv', 'w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerows(data)  # Writes all rows at once

# Open the file in binary read mode ('rb')
with open("../test-data/input/CMS_HCC_v28_2026_Final.csv", "rb") as file_to_upload:
    # Format the payload using the dictionary format: {"form_field_name": file_tuple}
    # The form field name must exactly match the variable name in your FastAPI path operation
    csv_files = {"file": ("CMS_HCC_v28_2026_Final.csv", file_to_upload, "text/csv")}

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

# Delete a temporary file after submitting a job
import os
try:
    os.remove(f'../test-data/input/CMS_HCC_v28_2026_Final.csv')
except FileNotFoundError:
    pass

# wait till task is complete
time.sleep(20)

# query task_id ########################################################################################################
# query enqueued, scheduled, completed tasks
query_task_url = f"{BATCH_RISKADJ_URL}/query-batch-status/{task_id}?detail=true"
response = requests.get(query_task_url, params=request_parameters)
if response.status_code == 200:
    task_result = response.json()
    print(f"'task_result': {task_result['result']}")
else:
    print(f"Response Body: {response.json()}")
    exit(1)

# delete the task_id ###################################################################################################
delete_task_url = f"{BATCH_RISKADJ_URL}/delete-completed-task-id/{task_id}"
token_headers = {
    "Authorization": f"Bearer {access_token}",
    "Accept": "application/json"
}

response = requests.delete(delete_task_url, headers=token_headers) # , params=request_parameters)
if response.status_code == 200:
    print(f"Response Body: {response.json()}")  # None
else:
    print(f"Status Code: {response.status_code}")
    print(f"Response Body: {response.json()}")
    exit(1)

# query task_id again - should not exist ###############################################################################
# query enqueued, scheduled, completed tasks
response = requests.get(query_task_url, params=request_parameters)
# task_id is deleted and you should get the status_code 400
if response.status_code == 400:
    task_result = response.json()
    print(f"task_result: {task_result['detail']}")
    exit(0)
else:
    print(f"Status Code: {response.status_code}")
    print(f"Response Body: {response.json()}")
    exit(1)