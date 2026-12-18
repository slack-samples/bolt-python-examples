import os

from slack_sdk import WebClient

# Read a token from an environment variable
token = os.environ.get("SLACK_TOKEN")

# Initialize
client = WebClient(token=token)

# Call the todos.update method
response = client.todos_update(
    todo_id="bWVzc2FnZTpDMDEyMzQ1Njc4OToxNzUyODk5OTk5LjAwMDEwMDo",
    status="completed",
)

# Inspect the response
print(response)
