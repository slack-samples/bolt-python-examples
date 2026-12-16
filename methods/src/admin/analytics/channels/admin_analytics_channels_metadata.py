import os

from slack_sdk import WebClient

# Read a token from an environment variable
token = os.environ.get("SLACK_TOKEN")

# Initialize
client = WebClient(token=token)

# Call the admin.analytics.channels.metadata method
response = client.admin_analytics_channels_metadata(
    team_id="T1234567890",
    privacy="all",
    query="launch",
)

# Inspect the response
print(response)
