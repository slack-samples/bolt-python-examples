import os
import time

from slack_sdk import WebClient

# Read a token from an environment variable
token = os.environ.get("SLACK_TOKEN")

# Initialize
client = WebClient(token=token)

# Call the slackbot.traces.list method
day = 24 * 60 * 60
until = int(time.time()) - day
response = client.slackbot_traces_list(
    since=until - 7 * day,
    until=until,
)

# Inspect the response
print(response)
