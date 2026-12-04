import os

from slack_sdk import WebClient

# Read a token from an environment variable
token = os.environ.get("SLACK_TOKEN")

# Initialize
client = WebClient(token=token)

# Call the slackbot.skillSets.items.remove method
response = client.slackbot_skillSets_items_remove(
    skill_set_id="F0789IJKL",
    skill_ids=[
        "F0123ABCD",
        "F0456EFGH",
    ],
)

# Inspect the response
print(response)
