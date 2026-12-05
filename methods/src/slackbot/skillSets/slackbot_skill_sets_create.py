import os

from slack_sdk import WebClient

# Read a token from an environment variable
token = os.environ.get("SLACK_TOKEN")

# Initialize
client = WebClient(token=token)

# Call the slackbot.skillSets.create method
response = client.slackbot_skillSets_create(
    display_name="Sales toolkit",
    description="Skills for preparing customer calls and following up on deals.",
)

# Inspect the response
print(response)
