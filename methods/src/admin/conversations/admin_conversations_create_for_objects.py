import os

from slack_sdk import WebClient

# Read a token from an environment variable
token = os.environ.get("SLACK_TOKEN")

# Initialize
client = WebClient(token=token)

# Call the admin.conversations.createForObjects method
response = client.admin_conversations_createForObjects(
    object_id="0019000000DmehKAAR",
    salesforce_org_id="00DGC00000024hsuWY",
    invite_object_team=True,
)

# Inspect the response
print(response)
