import os

from slack_sdk import WebClient

# Read a token from an environment variable
token = os.environ.get("SLACK_TOKEN")

# Initialize
client = WebClient(token=token)

# Call the bookmarks.edit method
response = client.bookmarks_edit(
    channel_id="C1RQ000",
    bookmark_id="Bk033XFJ9BTJ",
    title="bookmark-1",
    link="https://google.com",
    emoji=":clap:",
)

# Inspect the response
print(response)
