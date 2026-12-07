# Test Client Configuration File
# Endpoint URL for Batch Risk Adjustment Calculations
BATCH_RISKADJ_URL="https://batch-riskadj-ffecc7g0afevccce.westus3-01.azurewebsites.net"
# BATCH_RISKADJ_URL="http://127.0.0.1:8000"

# User Credential: Payload matching the UserRegister schema
oauth_email = {
    "email": "hyun.stephan@gmail.com",
    "password": "Hangeul#5710"
    # "email": "{your_email_address}",
    # "password": "{ayour_password}"
}

# Admin Credential: Purging Tasks
admin_email = {
    "email": "info@medicareinformatics.com",
    "password": "Hangeul#5710"
    # "email": "{admin_email_address}",
    # "password": "{admin_password}"
}