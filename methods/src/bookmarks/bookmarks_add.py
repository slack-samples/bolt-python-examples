import os

from slack_sdk import WebClient

# Read a token from an environment variable
token = os.environ.get("SLACK_TOKEN")

# Initialize
client = WebClient(token=token)

# Call the bookmarks.add method
response = client.bookmarks_add(
    channel_id="C123TGZ4XYX",
    title="bookmark-example",
    type="link",
    link="http://slack.com",
)

# Inspect the response
print(response)
