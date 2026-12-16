import os

from slack_sdk import WebClient

# Read a token from an environment variable
token = os.environ.get("SLACK_TOKEN")

# Initialize
client = WebClient(token=token)

# Call the apps.managedInstall method
response = client.apps_managedInstall(
    app_id="A0123456789",
    team_ids=["T00000001", "T00000002"],
)

# Inspect the response
print(response)
