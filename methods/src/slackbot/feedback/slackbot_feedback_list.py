import os
import time

from slack_sdk import WebClient

# Read a token from an environment variable
token = os.environ.get("SLACK_TOKEN")

# Initialize
client = WebClient(token=token)

# Call the slackbot.feedback.list method
response = client.slackbot_feedback_list(
    since=int(time.time()) - 7 * 24 * 60 * 60,
    until=int(time.time()),
)

# Inspect the response
print(response)
