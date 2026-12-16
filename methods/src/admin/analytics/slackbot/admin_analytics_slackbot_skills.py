import os

from slack_sdk import WebClient

# Read a token from an environment variable
token = os.environ.get("SLACK_TOKEN")

# Initialize
client = WebClient(token=token)

# Call the admin.analytics.slackbot.skills method
response = client.admin_analytics_slackbot_skills(
    date="2026-09-13",
)

# Inspect the response
print(response)
