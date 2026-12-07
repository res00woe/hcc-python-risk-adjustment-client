import os
import re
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

# download the sample input csv file ###################################################################################
download_url = f"{BATCH_RISKADJ_URL}/download-sample-cmshcc-input-csv"

# response = requests.get(query_queue_url, headers=query_headers)
response = requests.get(download_url)
# if response.status_code == 200:
#     print(f"Response Body: {response.json()}")
# Open local file in write-binary mode and stream blocks into it
response.raise_for_status()
# print(os.getcwd())
# print(os.listdir('.'))
content_disposition = response.headers.get("content-disposition")
output_filename = None
if content_disposition:
    # Extract the filename using a regular expression
    match = re.search(r'filename=["\']?(.*?)["\']?$', content_disposition)
    if match:
        output_filename = match.group(1)
output_filename =  os.path.join('..\\test-data\\download', output_filename)
with open(output_filename, "w", encoding="utf-8") as file:
    for line in response.iter_lines(chunk_size=8192, decode_unicode=True):
        if line:  # filter out keep-alive new chunks
            # print(line, file)
            file.write(line + '\n')
print(f"File successfully downloaded the sample CMS-HCC input CSV file and saved to {output_filename}")

# query batch task queue to get the task ID to be used for testing #####################################################
query_queue_url = f"{BATCH_RISKADJ_URL}/query-batch-queue"
query_headers = {
    "Authorization": f"Bearer {access_token}",
    "Accept": "application/json"
}

response = requests.get(query_queue_url, headers=query_headers)

# Get the first task ID
cmshcc_task_id = None
hhshcc_task_id = None
rxhcc_task_id = None
esrd_task_id = None
if response.status_code == 200:
    response_json = response.json()
    # enqueued_count = response.json()['enqueued_count']
    # enqueued_ids = response_json['enqueued_ids']
    result_ids = response_json['completed_task_status']
    for item in result_ids:
        if item['model'] == 'CMS_HCC':
            cmshcc_task_id = item['id']
            if hhshcc_task_id is not None and rxhcc_task_id is not None and esrd_task_id is not None:
                break
        if item['model']  == 'HHS_HCC':
            hhshcc_task_id = item['id']
            if cmshcc_task_id is not None and rxhcc_task_id is not None and esrd_task_id is not None:
                break
        if item['model'] == 'RxHCC':
            rxhcc_task_id = item['id']
            if cmshcc_task_id is not None and hhshcc_task_id is not None and esrd_task_id is not None:
                break
        if item['model'] == 'ESRD':
            esrd_task_id = item['id']
            if cmshcc_task_id is not None and hhshcc_task_id is not None and rxhcc_task_id is not None:
                break

print(f'Task ID to be used for download CMS-HCC output CSV: {cmshcc_task_id}')
# task_id = '7166b1e0-99de-4606-92c2-be3f8b303874'
# task_id = 'ba471135-94a8-45a0-99bb-f7149968b646'
cmshcc_task_id = "942c8f47-5295-4c85-a05f-3dc3f89673ed"

# download csv file using the task ID ##################################################################################
if cmshcc_task_id is not None:
    download_url = f"{BATCH_RISKADJ_URL}/download-csv/{cmshcc_task_id}"
    # response = requests.get(query_queue_url, headers=query_headers)
    response = requests.get(download_url)
    # if response.status_code == 200:
    #     print(f"Response Body: {response.json()}")
    # Open local file in write-binary mode and stream blocks into it
    response.raise_for_status()
    # print(os.getcwd())
    # print(os.listdir('.'))
    content_disposition = response.headers.get("content-disposition")
    output_filename = None
    if content_disposition:
        # Extract the filename using a regular expression
        match = re.search(r'filename=["\']?(.*?)["\']?$', content_disposition)
        if match:
            output_filename = match.group(1)
    output_filename =  os.path.join('..\\test-data\\download', output_filename)
    with open(output_filename, "w", encoding="utf-8") as file:
        for line in response.iter_lines(chunk_size=8192, decode_unicode=True):
            if line:  # filter out keep-alive new chunks
                # print(line, file)
                file.write(line + '\n')
    print(f"File successfully downloaded CSV file and saved to {output_filename}")

# download json file using the task ID #################################################################################
if cmshcc_task_id is not None:
    download_url = f"{BATCH_RISKADJ_URL}/download-json/{cmshcc_task_id}"
    # response = requests.get(query_queue_url, headers=query_headers)
    response = requests.get(download_url)
    # if response.status_code == 200:
    #     print(f"Response Body: {response.json()}")
    # Open local file in write-binary mode and stream blocks into it
    response.raise_for_status()
    # print(os.getcwd())
    # print(os.listdir('.'))
    content_disposition = response.headers.get("content-disposition")
    output_filename = None
    if content_disposition:
        # Extract the filename using a regular expression
        match = re.search(r'filename=["\']?(.*?)["\']?$', content_disposition)
        if match:
            output_filename = match.group(1)
    output_filename =  os.path.join('..\\test-data\\download', output_filename)
    with open(output_filename, "w", encoding="utf-8") as file:
        for line in response.iter_lines(chunk_size=8192, decode_unicode=True):
            if line:  # filter out keep-alive new chunks
                # print(line, file)
                file.write(line.decode("utf-8") + '\n')
    print(f"File successfully downloaded JSON file and saved to {output_filename}")

# download the sample output csv file ##################################################################################
download_url = f"{BATCH_RISKADJ_URL}/download-sample-cmshcc-output-csv"

# response = requests.get(query_queue_url, headers=query_headers)
response = requests.get(download_url)
# if response.status_code == 200:
#     print(f"Response Body: {response.json()}")
# Open local file in write-binary mode and stream blocks into it
print(f"{response.status_code}")
# print(f"{response.json()}")
# response.raise_for_status()
# print(os.getcwd())
# print(os.listdir('.'))
content_disposition = response.headers.get("content-disposition")
output_filename = None
if content_disposition:
    # Extract the filename using a regular expression
    match = re.search(r'filename=["\']?(.*?)["\']?$', content_disposition)
    if match:
        output_filename = match.group(1)
output_filename =  os.path.join('..\\test-data\\download', output_filename)
with open(output_filename, "w", encoding="utf-8") as file:
    for line in response.iter_lines(chunk_size=8192, decode_unicode=True):
        if line:  # filter out keep-alive new chunks
            # print(line, file)
            file.write(line + '\n')
print(f"File successfully downloaded the sample CMS-HCC output CSV file and saved to {output_filename}")

# download json file using the task ID #################################################################################
if cmshcc_task_id is not None:
    download_url = f"{BATCH_RISKADJ_URL}/download-json/{cmshcc_task_id}"
    # response = requests.get(query_queue_url, headers=query_headers)
    response = requests.get(download_url)
    # if response.status_code == 200:
    #     print(f"Response Body: {response.json()}")
    # Open local file in write-binary mode and stream blocks into it
    response.raise_for_status()
    # print(os.getcwd())
    # print(os.listdir('.'))
    content_disposition = response.headers.get("content-disposition")
    output_filename = None
    if content_disposition:
        # Extract the filename using a regular expression
        match = re.search(r'filename=["\']?(.*?)["\']?$', content_disposition)
        if match:
            output_filename = match.group(1)
    output_filename =  os.path.join('..\\test-data\\download', output_filename)
    with open(output_filename, "w", encoding="utf-8") as file:
        for line in response.iter_lines(chunk_size=8192):
            if line:  # filter out keep-alive new chunks
                # print(line, file)
                # file.write(line.extend(b'\n'))
                # file.write(line + b'\n')
                file.write(line.decode() + '\n')
    print(f"File successfully downloaded CMS-HCC JSON file and saved to {output_filename}")

# download sample CMS-HCC output json file #############################################################################
download_url = f"{BATCH_RISKADJ_URL}/download-sample-cmshcc-output-json"

# response = requests.get(query_queue_url, headers=query_headers)
response = requests.get(download_url)
# if response.status_code == 200:
#     print(f"Response Body: {response.json()}")
# Open local file in write-binary mode and stream blocks into it
response.raise_for_status()
# print(os.getcwd())
# print(os.listdir('.'))
content_disposition = response.headers.get("content-disposition")
output_filename = None
if content_disposition:
    # Extract the filename using a regular expression
    match = re.search(r'filename=["\']?(.*?)["\']?$', content_disposition)
    if match:
        output_filename = match.group(1)
output_filename =  os.path.join('..\\test-data\\download', output_filename)
with open(output_filename, "w", encoding="utf-8") as file:
    for line in response.iter_lines(chunk_size=8192):
        if line:  # filter out keep-alive new chunks
            # print(line, file)
            # file.write(line.extend(b'\n'))
            # file.write(line + b'\n')
            file.write(line.decode() + '\n')
print(f"File successfully downloaded the sample CMS-HCC output JSON file and saved to {output_filename}")

# query the task status using the task ID ##############################################################################
if cmshcc_task_id is not None:
    query_queue_url = f"{BATCH_RISKADJ_URL}/query-batch/{cmshcc_task_id}"

    query_headers = {
        "Authorization": f"Bearer {access_token}",
        "Accept": "application/json"
    }

    # Define your query parameters in a dictionary
    query_params = {
        "detail": True
    }

    # response = requests.get(query_queue_url, headers=query_headers)
    response = requests.get(query_queue_url, query_params, headers=query_headers)
    response.raise_for_status()
    response_dict = response.json()
    response_result_dict = response_dict['result']
    print(f"Complete: {response_dict['complete']}")
    print(f"Response Complete Time: {response_result_dict['completion_time']}")
    print(f"Response Elapsed Time: {response_result_dict['submission_time']}")
    print(f"Response Start Time: {response_result_dict['elapsed_time']}")
    result_dict = response_result_dict['results']
    # print(f"Response Result: {result_dict}")
    member_ids = list(result_dict.keys())
    summary_list = result_dict[member_ids[0]]['summaries']
    print(f"Member ID: {member_ids[0]} - Payment Risk Score: {next((d['value'] for d in summary_list if d['variable'] == 'PAYMENT_RISK_SCORE'), None)}")

# download the sample HHS-HCC input csv file ###########################################################################
download_url = f"{BATCH_RISKADJ_URL}/download-sample-hhshcc-input-csv"

# response = requests.get(query_queue_url, headers=query_headers)
response = requests.get(download_url)
# if response.status_code == 200:
#     print(f"Response Body: {response.json()}")
# Open local file in write-binary mode and stream blocks into it
response.raise_for_status()
# print(os.getcwd())
# print(os.listdir('.'))
content_disposition = response.headers.get("content-disposition")
output_filename = None
if content_disposition:
    # Extract the filename using a regular expression
    match = re.search(r'filename=["\']?(.*?)["\']?$', content_disposition)
    if match:
        output_filename = match.group(1)
output_filename =  os.path.join('..\\test-data\\download', output_filename)
with open(output_filename, "w", encoding="utf-8") as file:
    for line in response.iter_lines(chunk_size=8192, decode_unicode=True):
        if line:  # filter out keep-alive new chunks
            # print(line, file)
            file.write(line + '\n')
print(f"File successfully downloaded the sample HHS-HCC input CSV file and saved to {output_filename}")

# download the sample output csv file ##################################################################################
download_url = f"{BATCH_RISKADJ_URL}/download-sample-hhshcc-output-csv"

# response = requests.get(query_queue_url, headers=query_headers)
response = requests.get(download_url)
# if response.status_code == 200:
#     print(f"Response Body: {response.json()}")
# Open local file in write-binary mode and stream blocks into it
# print(f"{response.status_code}")
# print(f"{response.json()}")
# response.raise_for_status()
# print(os.getcwd())
# print(os.listdir('.'))
content_disposition = response.headers.get("content-disposition")
output_filename = None
if content_disposition:
    # Extract the filename using a regular expression
    match = re.search(r'filename=["\']?(.*?)["\']?$', content_disposition)
    if match:
        output_filename = match.group(1)
output_filename =  os.path.join('..\\test-data\\download', output_filename)
with open(output_filename, "w", encoding="utf-8") as file:
    for line in response.iter_lines(chunk_size=8192, decode_unicode=True):
        if line:  # filter out keep-alive new chunks
            # print(line, file)
            file.write(line + '\n')
print(f"File successfully downloaded the sample HHS-HCC output CSV file and saved to {output_filename}")

# download sample HHS-HCC output json file #############################################################################
download_url = f"{BATCH_RISKADJ_URL}/download-sample-hhshcc-output-json"

# response = requests.get(query_queue_url, headers=query_headers)
response = requests.get(download_url)
# if response.status_code == 200:
#     print(f"Response Body: {response.json()}")
# Open local file in write-binary mode and stream blocks into it
response.raise_for_status()
# print(os.getcwd())
# print(os.listdir('.'))
content_disposition = response.headers.get("content-disposition")
output_filename = None
if content_disposition:
    # Extract the filename using a regular expression
    match = re.search(r'filename=["\']?(.*?)["\']?$', content_disposition)
    if match:
        output_filename = match.group(1)
output_filename = os.path.join('..\\test-data\\download', output_filename)
with open(output_filename, "w", encoding="utf-8") as file:
    for line in response.iter_lines(chunk_size=8192):
        if line:  # filter out keep-alive new chunks
            # print(line, file)
            # file.write(line.extend(b'\n'))
            # file.write(line + b'\n')
            file.write(line.decode() + '\n')
print(f"File successfully downloaded the sample HHS-HCC output JSON file and saved to {output_filename}")

# query the task status using the task ID ##############################################################################
if hhshcc_task_id is not None:
    query_queue_url = f"{BATCH_RISKADJ_URL}/query-batch/{hhshcc_task_id}"

    query_headers = {
        "Authorization": f"Bearer {access_token}",
        "Accept": "application/json"
    }

    # Define your query parameters in a dictionary
    query_params = {
        "detail": True
    }

    # response = requests.get(query_queue_url, headers=query_headers)
    response = requests.get(query_queue_url, query_params, headers=query_headers)
    response.raise_for_status()
    response_dict = response.json()
    response_result_dict = response_dict['result']
    print(f"Complete: {response_dict['complete']}")
    print(f"Response Complete Time: {response_result_dict['completion_time']}")
    print(f"Response Elapsed Time: {response_result_dict['submission_time']}")
    print(f"Response Start Time: {response_result_dict['elapsed_time']}")
    result_dict = response_result_dict['results']
    # print(f"Response Result: {result_dict}")
    member_ids = list(result_dict.keys())
    summary_list = result_dict[member_ids[0]]['summaries']
    print(
        f"Member ID: {member_ids[0]} - CSR Adjusted Score: {next((d['value'] for d in summary_list if d['variable'] == 'CSR_ADJUSTED_SCORE'), None)}")

# download the sample RxHCC input csv file ###########################################################################
download_url = f"{BATCH_RISKADJ_URL}/download-sample-rxhcc-input-csv"

# response = requests.get(query_queue_url, headers=query_headers)
response = requests.get(download_url)
# if response.status_code == 200:
#     print(f"Response Body: {response.json()}")
# Open local file in write-binary mode and stream blocks into it
response.raise_for_status()
# print(os.getcwd())
# print(os.listdir('.'))
content_disposition = response.headers.get("content-disposition")
output_filename = None
if content_disposition:
    # Extract the filename using a regular expression
    match = re.search(r'filename=["\']?(.*?)["\']?$', content_disposition)
    if match:
        output_filename = match.group(1)
output_filename =  os.path.join('..\\test-data\\download', output_filename)
with open(output_filename, "w", encoding="utf-8") as file:
    for line in response.iter_lines(chunk_size=8192, decode_unicode=True):
        if line:  # filter out keep-alive new chunks
            # print(line, file)
            file.write(line + '\n')
print(f"File successfully downloaded the sample RxHCC input CSV file and saved to {output_filename}")

# download the sample output csv file ##################################################################################
download_url = f"{BATCH_RISKADJ_URL}/download-sample-rxhcc-output-csv"

# response = requests.get(query_queue_url, headers=query_headers)
response = requests.get(download_url)
# if response.status_code == 200:
#     print(f"Response Body: {response.json()}")
# Open local file in write-binary mode and stream blocks into it
# print(f"{response.status_code}")
# print(f"{response.json()}")
# response.raise_for_status()
# print(os.getcwd())
# print(os.listdir('.'))
content_disposition = response.headers.get("content-disposition")
output_filename = None
if content_disposition:
    # Extract the filename using a regular expression
    match = re.search(r'filename=["\']?(.*?)["\']?$', content_disposition)
    if match:
        output_filename = match.group(1)
output_filename =  os.path.join('..\\test-data\\download', output_filename)
with open(output_filename, "w", encoding="utf-8") as file:
    for line in response.iter_lines(chunk_size=8192, decode_unicode=True):
        if line:  # filter out keep-alive new chunks
            # print(line, file)
            file.write(line + '\n')
print(f"File successfully downloaded the sample RxHCC output CSV file and saved to {output_filename}")

# download sample RxHCC output json file #############################################################################
download_url = f"{BATCH_RISKADJ_URL}/download-sample-rxhcc-output-json"

# response = requests.get(query_queue_url, headers=query_headers)
response = requests.get(download_url)
# if response.status_code == 200:
#     print(f"Response Body: {response.json()}")
# Open local file in write-binary mode and stream blocks into it
response.raise_for_status()
# print(os.getcwd())
# print(os.listdir('.'))
content_disposition = response.headers.get("content-disposition")
output_filename = None
if content_disposition:
    # Extract the filename using a regular expression
    match = re.search(r'filename=["\']?(.*?)["\']?$', content_disposition)
    if match:
        output_filename = match.group(1)
output_filename = os.path.join('..\\test-data\\download', output_filename)
with open(output_filename, "w", encoding="utf-8") as file:
    for line in response.iter_lines(chunk_size=8192):
        if line:  # filter out keep-alive new chunks
            # print(line, file)
            # file.write(line.extend(b'\n'))
            # file.write(line + b'\n')
            file.write(line.decode() + '\n')
print(f"File successfully downloaded the sample RxHCC output JSON file and saved to {output_filename}")

# query the task status using the task ID ##############################################################################
if rxhcc_task_id is not None:
    query_queue_url = f"{BATCH_RISKADJ_URL}/query-batch/{rxhcc_task_id}"

    query_headers = {
        "Authorization": f"Bearer {access_token}",
        "Accept": "application/json"
    }

    # Define your query parameters in a dictionary
    query_params = {
        "detail": True
    }

    # response = requests.get(query_queue_url, headers=query_headers)
    response = requests.get(query_queue_url, query_params, headers=query_headers)
    response.raise_for_status()
    response_dict = response.json()
    response_result_dict = response_dict['result']
    print(f"Complete: {response_dict['complete']}")
    print(f"Response Complete Time: {response_result_dict['completion_time']}")
    print(f"Response Elapsed Time: {response_result_dict['submission_time']}")
    print(f"Response Start Time: {response_result_dict['elapsed_time']}")
    result_dict = response_result_dict['results']
    # print(f"Response Result: {result_dict}")
    member_ids = list(result_dict.keys())
    summary_list = result_dict[member_ids[0]]['summaries']
    print(
        f"Member ID: {member_ids[0]} - CSR Adjusted Score: {next((d['value'] for d in summary_list if d['variable'] == 'CSR_ADJUSTED_SCORE'), None)}")