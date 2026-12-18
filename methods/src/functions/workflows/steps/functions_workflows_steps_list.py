import os

from slack_sdk import WebClient

# Read a token from an environment variable
token = os.environ.get("SLACK_TOKEN")

# Initialize
client = WebClient(token=token)

# Call the functions.workflows.steps.list method
response = client.functions_workflows_steps_list(
    function_id="Fn010N",
    workflow_id="WfABC123",
)

# Inspect the response
print(response)
