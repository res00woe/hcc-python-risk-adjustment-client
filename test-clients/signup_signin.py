import requests

from test_client_config import BATCH_RISKADJ_URL, oauth_email

########################################################################################################################
# Signup a new user
########################################################################################################################
url_register = f"{BATCH_RISKADJ_URL}/register"

response = requests.post(url_register, json=oauth_email)

# Process the response
print(f"Status Code: {response.status_code}")
print(f"Response Body: {response.json()}")

########################################################################################################################
# Signin
########################################################################################################################
url_signin = f"{BATCH_RISKADJ_URL}/token"

response = requests.post(url_signin, data=oauth_email)
# Process the response
if response.status_code == 200:
    # access_token = response.json()["access_token"]
    # token_type = response.json()["token_type"]
    token_data = response.json()
    print("Access Token:", token_data["access_token"])
    access_token = token_data["access_token"]
    print("Token Type:", token_data["token_type"])
else:
    print("Login failed:", response.text)

# print(f"Status Code: {response.status_code}")
# print(f"Response Body: {response.json()}")
