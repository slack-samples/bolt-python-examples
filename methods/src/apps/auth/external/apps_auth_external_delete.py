import os

from slack_sdk import WebClient

# Read a token from an environment variable
token = os.environ.get("SLACK_TOKEN")

# Initialize
client = WebClient(token=token)

# Call the apps.auth.external.delete method
response = client.apps_auth_external_delete(
    app_id="A12345",
)

# Inspect the response
print(response)
