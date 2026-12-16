import os

from slack_sdk import WebClient

# Read a token from an environment variable
token = os.environ.get("SLACK_TOKEN")

# Initialize
client = WebClient(token=token)

# Call the functions.distributions.permissions.list method
response = client.functions_distributions_permissions_list(
    function_id="Fn12345",
)

# Inspect the response
print(response)
