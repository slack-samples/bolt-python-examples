import os

from slack_sdk import WebClient

# Read a token from an environment variable
token = os.environ.get("SLACK_TOKEN")

# Initialize
client = WebClient(token=token)

# Call the workflows.triggers.permissions.remove method
response = client.workflows_triggers_permissions_remove(
    trigger_id="Ft0000000001",
    user_ids=["U0000000001", "U0000000002"],
)

# Inspect the response
print(response)
