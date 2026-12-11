import os

from slack_sdk import WebClient

# Read a token from an environment variable
token = os.environ.get("SLACK_TOKEN")

# Initialize
client = WebClient(token=token)

# Call the slackbot.feedback.list method
response = client.slackbot_feedback_list(
    since=1790985600,
    until=1791244800,
)

# Inspect the response
print(response)
