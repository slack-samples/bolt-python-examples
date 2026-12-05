import os

from slack_sdk import WebClient

# Read a token from an environment variable
token = os.environ.get("SLACK_TOKEN")

# Initialize
client = WebClient(token=token)

# Call the slackbot.skillSets.list method
response = client.slackbot_skillSets_list(
    filter="owned",
)

# Inspect the response
print(response)
