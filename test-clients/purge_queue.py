import requests

from test_client_config import BATCH_RISKADJ_URL, admin_email

# Purge all the tasks in the completed queue requires the administrator privileges #####################################
# Get the Access Token
url_token = f"{BATCH_RISKADJ_URL}/token"

response =  requests.post(url_token, data=admin_email)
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

# Purge all enqueued (pending) tasks
purge_enqueued_url = f"{BATCH_RISKADJ_URL}/purge-batch-enqueued"

query_headers = {
    "Authorization": f"Bearer {access_token}",
    "Accept": "application/json"
}

response = requests.get(purge_enqueued_url, headers=query_headers)

print(f"Status Code: {response.status_code}")
print(f"Response Body: {response.json()}")
if response.status_code != 200:
    exit(1)

# Purge all results
purge_results_url = f"{BATCH_RISKADJ_URL}/purge-batch-results"

query_headers = {
    "Authorization": f"Bearer {access_token}",
    "Accept": "application/json"
}

response = requests.get(purge_results_url, headers=query_headers)

print(f"Status Code: {response.status_code}")
print(f"Response Body: {response.json()}")


query_queue_url = f"{BATCH_RISKADJ_URL}/query-batch-queue"

query_headers = {
    "Authorization": f"Bearer {access_token}",
    "Accept": "application/json"
}

response = requests.get(query_queue_url, headers=query_headers)

print(f"Status Code: {response.status_code}")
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