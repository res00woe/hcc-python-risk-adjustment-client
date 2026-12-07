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

query_queue_url = f"{BATCH_RISKADJ_URL}/query-batch-queue"
token_headers = {
    "Authorization": f"Bearer {access_token}",
    "Accept": "application/json"
}

response = requests.get(query_queue_url, headers=token_headers)

print(f"Status Code: {response.status_code}")
if response.status_code == 200:
    response_json = response.json()
    enqueued_count = response.json()['enqueued_count']
    scheduled_count = response.json()['scheduled_count']
    completed_count = response.json()['completed_count']
    enqueued_tasks = response_json['enqueued_task_status']
    scheduled_tasks = response_json['scheduled_task_status']
    result_tasks = response_json['completed_task_status']

    enqueued_task_ids = [] if len(enqueued_tasks) ==0 else [enqueued_id['id'] for enqueued_id in enqueued_tasks]
    print(f"'enqueued_tasks': {enqueued_count} - {enqueued_task_ids}, ")
    # token_headers = {
    #     "Authorization": f"Bearer {access_token}",
    #     "Accept": "application/json"
    # }

    # Define your query parameters in a dictionary
    query_params = {
        "detail": True
    }

    for task_id in enqueued_task_ids:
        query_queue_url = f"{BATCH_RISKADJ_URL}/query-batch/{task_id}"
        response = requests.get(query_queue_url, params=query_params, headers=token_headers)
        # if response.status_code == 200:
        print(f"Response Body: {response.json()}")

    scheduled_task_ids = [] if len(scheduled_tasks) ==0 else [schedule_id['id'] for schedule_id in scheduled_tasks]
    print(f"'scheduled_tasks': {scheduled_count} - {scheduled_task_ids}")

    for task_id in scheduled_task_ids:
        query_queue_url = f"{BATCH_RISKADJ_URL}/query-batch/{task_id}"
        # response = requests.get(query_queue_url, headers=query_headers)
        response = requests.get(query_queue_url, params=query_params, headers=token_headers)
        # if response.status_code == 200:
        #     print(f"Response Body: {response.json()}")
        print(f"Response Body: {response.json()}")

    result_task_ids = [] if len(result_tasks) ==0 else [result_id['id'] for result_id in result_tasks]
    print(f"'completed_tasks': {completed_count} - {result_task_ids}")

    # Completed Tasks
    for task_id in result_task_ids:
        query_queue_url = f"{BATCH_RISKADJ_URL}/query-batch/{task_id}"
        response = requests.get(query_queue_url, params=query_params, headers=token_headers)
        # if response.status_code == 200:
        #     print(f"Response Body: {response.json()}")
        print(f"Response Body: {response.json()}")
else:
    print("Login failed:", response.text)
    print(f"Response Body: {response.json()}")

