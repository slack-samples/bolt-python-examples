import os

from slack_sdk import WebClient

# Read a token from an environment variable
token = os.environ.get("SLACK_TOKEN")

# Initialize
client = WebClient(token=token)

# Call the assistant.threads.setTitle method
response = client.assistant_threads_setTitle(
    title="Holidays this year",
    channel_id="D324567865",
    thread_ts="1786543.345678",
)

# Inspect the response
print(response)
