import os

from slack_sdk import WebClient

# Read a token from an environment variable
token = os.environ.get("SLACK_TOKEN")

# Initialize
client = WebClient(token=token)

# Call the assistant.threads.setStatus method
response = client.assistant_threads_setStatus(
    status="is working on your request...",
    channel_id="D324567865",
    thread_ts="1724264405.531769",
)

# Inspect the response
print(response)
