import os

from slack_sdk import WebClient

# Read a token from an environment variable
token = os.environ.get("SLACK_TOKEN")

# Initialize
client = WebClient(token=token)

# Call the bookmarks.list method
response = client.bookmarks_list(
    channel_id="C1RQ000",
)

# Inspect the response
print(response)
