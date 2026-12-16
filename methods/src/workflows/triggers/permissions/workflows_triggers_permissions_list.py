import os

from slack_sdk import WebClient

# Read a token from an environment variable
token = os.environ.get("SLACK_TOKEN")

# Initialize
client = WebClient(token=token)

# Call the workflows.triggers.permissions.list method
response = client.workflows_triggers_permissions_list(
    trigger_id="Ft0000000001",
)

# Inspect the response
print(response)
