import os

from slack_sdk import WebClient

# Read a token from an environment variable
token = os.environ.get("SLACK_TOKEN")

# Initialize
client = WebClient(token=token)

# Call the admin.conversations.linkObjects method
response = client.admin_conversations_linkObjects(
    channel="C0123456789",
    record_id="0019000000DmehKAAR",
    salesforce_org_id="00DGC00000024hsuWY",
)

# Inspect the response
print(response)
