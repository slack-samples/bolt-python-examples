import os

from slack_sdk import WebClient

# Read a token from an environment variable
token = os.environ.get("SLACK_TOKEN")

# Initialize
client = WebClient(token=token)

# Call the admin.conversations.unlinkObjects method
response = client.admin_conversations_unlinkObjects(
    channel="C0123456789",
    new_name="unlinked-channel",
)

# Inspect the response
print(response)
