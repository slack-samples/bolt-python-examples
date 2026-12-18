import os

from slack_sdk import WebClient

# Read a token from an environment variable
token = os.environ.get("SLACK_TOKEN")

# Initialize
client = WebClient(token=token)

# Call the bookmarks.remove method
response = client.bookmarks_remove(
    channel_id="C1RQ000",
    bookmark_id="Bk033XFJ9BTJ",
)

# Inspect the response
print(response)
