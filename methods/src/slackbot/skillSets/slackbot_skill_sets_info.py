import os

from slack_sdk import WebClient

# Read a token from an environment variable
token = os.environ.get("SLACK_TOKEN")

# Initialize
client = WebClient(token=token)

# Call the slackbot.skillSets.info method
response = client.slackbot_skillSets_info(
    skill_set_id="F0789IJKL",
)

# Inspect the response
print(response)
