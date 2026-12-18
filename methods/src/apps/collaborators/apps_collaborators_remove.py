import os

from slack_sdk import WebClient

# Read a token from an environment variable
token = os.environ.get("SLACK_TOKEN")

# Initialize
client = WebClient(token=token)

# Call the apps.collaborators.remove method
response = client.apps_collaborators_remove(
    app_id="A0123456789",
    user_id="U0123456789",
)

# Inspect the response
print(response)
