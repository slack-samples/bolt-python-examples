import os

from slack_sdk import WebClient

# Read a token from an environment variable
token = os.environ.get("SLACK_TOKEN")

# Initialize
client = WebClient(token=token)

# Call the admin.analytics.channels.activity method
response = client.admin_analytics_channels_activity(
    date="2026-09-30",
    team_id="T1234567890",
    privacy="all",
    channel_ids=["C0123ABCD", "C0456EFGH"],
)

# Inspect the response
print(response)
