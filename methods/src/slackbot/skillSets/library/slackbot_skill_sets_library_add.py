import os

from slack_sdk import WebClient

# Read a token from an environment variable
token = os.environ.get("SLACK_TOKEN")

# Initialize
client = WebClient(token=token)

# Call the slackbot.skillSets.library.add method
response = client.slackbot_skillSets_library_add(
    skill_set_id="F0789IJKL",
)

# Inspect the response
print(response)
