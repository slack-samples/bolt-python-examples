import os

from slack_sdk import WebClient

# Read a token from an environment variable
token = os.environ.get("SLACK_TOKEN")

# Initialize
client = WebClient(token=token)

# Call the todos.create method
response = client.todos_create(
    channel_id="C0123456789",
    message_ts="1752969600.000200",
)

# Inspect the response
print(response)
